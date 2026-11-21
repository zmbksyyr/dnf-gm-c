"""Exercise real PVF list/extract options with Windows-quoted Unicode paths."""
import argparse
from pathlib import Path
import subprocess


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--exe', required=True, type=Path)
    parser.add_argument('--output', required=True, type=Path)
    args = parser.parse_args()
    exe = args.exe.resolve()
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=True)

    def run(option):
        subprocess.run([str(exe), option], cwd=exe.parent, check=True, timeout=60)

    plain_list, quoted_list = output/'plain.txt', output/'中文 paths.txt'
    run('--pvf-list='+str(plain_list))
    run('--pvf-list='+str(quoted_list))
    assert plain_list.read_bytes() == quoted_list.read_bytes(), 'Quoted path changed list bytes'
    # PVF directory names retain the archive's original byte encoding.
    paths = plain_list.read_bytes().splitlines()
    assert b'town/town.lst' in paths, 'Expected real PVF town list'
    plain_file, quoted_file = output/'plain.bin', output/'中文 town list.bin'
    run('--pvf-extract=town/town.lst:'+str(plain_file))
    run('--pvf-extract=town/town.lst:'+str(quoted_file))
    assert plain_file.read_bytes(), 'Empty extraction'
    assert plain_file.read_bytes() == quoted_file.read_bytes(), 'Quoted path changed extraction bytes'
    embedded_option = output/'--selftest --pvf-list town.bin'
    run('--pvf-extract=town/town.lst:'+str(embedded_option))
    assert embedded_option.read_bytes() == plain_file.read_bytes(), 'Path text changed CLI mode'
    print('PASS real PVF list/extract with spaces and Unicode;', len(paths), 'paths')


if __name__ == '__main__':
    main()
