"""Ownership filtering must exclude the game bridge and the observing driver."""
import unittest

from regress.connection_owner import owned_queries


class QueryOwnershipTests(unittest.TestCase):
    def test_shared_user_does_not_make_another_process_a_gui_query(self):
        rows = [(1, 'windows-host:51000', 'SELECT inventory FROM taiwan_cain_2nd.inventory'),
                (2, 'localhost:40000', 'UPDATE dnf_gm_online_v1'),
                (3, 'windows-host:51001', 'SELECT ID,HOST,INFO FROM information_schema.PROCESSLIST'),
                (4, '::1:51002', 'another GUI connection'),
                (5, 'localhost', 'socket query')]
        self.assertEqual(owned_queries(rows, {51000}), [(1, rows[0][2])])
        self.assertEqual([row[0] for row in owned_queries(rows, {51000, 51002})], [1, 4])
        self.assertEqual(owned_queries(rows, set()), [])


if __name__ == '__main__':
    unittest.main()
