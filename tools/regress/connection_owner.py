"""Match SQL sessions to TCP connections owned by the actual GUI process."""
import ctypes
import socket
import struct


def client_ports(pid, server_port):
    """Established IPv4/IPv6 client ports, refreshed on each observation."""
    api = ctypes.WinDLL('iphlpapi').GetExtendedTcpTable
    api.argtypes = [ctypes.c_void_p, ctypes.POINTER(ctypes.c_ulong), ctypes.c_int,
                    ctypes.c_ulong, ctypes.c_int, ctypes.c_ulong]
    api.restype = ctypes.c_ulong
    ports = set()
    for family, width, state_offset, local_offset, remote_offset, pid_offset in (
        (socket.AF_INET, 24, 0, 8, 16, 20),
        (socket.AF_INET6, 56, 48, 20, 44, 52),
    ):
        size = ctypes.c_ulong()
        status = api(None, ctypes.byref(size), False, family, 5, 0)
        if status not in (0, 122):
            raise OSError(status, 'Cannot size the TCP ownership table')
        for attempt in range(3):
            buffer = ctypes.create_string_buffer(max(size.value, 4))
            status = api(buffer, ctypes.byref(size), False, family, 5, 0)
            if status != 122:
                break
        if status:
            raise OSError(status, 'Cannot read the TCP ownership table')
        raw = buffer.raw
        count = struct.unpack_from('<I', raw)[0]
        if len(raw) < 4 + count * width:
            raise ValueError('Truncated TCP ownership table')
        for index in range(count):
            offset = 4 + index * width
            owner = struct.unpack_from('<I', raw, offset + pid_offset)[0]
            state = struct.unpack_from('<I', raw, offset + state_offset)[0]
            remote = struct.unpack_from('>H', raw, offset + remote_offset)[0]
            if owner == pid and state == 5 and remote == server_port:
                ports.add(struct.unpack_from('>H', raw, offset + local_offset)[0])
    return ports


def owned_queries(rows, ports):
    """PROCESSLIST may resolve the source IP to a name; its client port remains."""
    result = []
    for identifier, host, info in rows:
        try:
            port = int(host.rsplit(':', 1)[1])
        except (AttributeError, IndexError, ValueError):
            continue
        if port in ports:
            result.append((identifier, (info or '')[:60]))
    return result
