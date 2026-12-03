"""A heap candidate must not skip a real empty-hover acceptance window."""
import unittest

from regress.grab_probe import builtin_hover_id


class HoverProbeTests(unittest.TestCase):
    def test_real_empty_slot_does_not_use_the_heap_scan_candidate(self):
        text = ('-- 内置基址（物品代码获取器 1.3）--\n'
                '  命中 0xF45AF5 · 指针槽 0x1AF424C · 对象 0x0 · id=0\n'
                '-- 扫描 --\n'
                '  命中: id=19210 名称=堅固的赤鐵長靴 策略=scan 候选=256 耗时=312ms\n')
        self.assertEqual(builtin_hover_id(text), 0)

    def test_live_slot_retains_its_id_even_when_scan_reports_a_different_item(self):
        text = ('  命中 0xF45AF5 · 指针槽 0x1AF424C · 对象 0x1ABCD · id=27600\n'
                '  命中: id=19210 策略=scan\n')
        self.assertEqual(builtin_hover_id(text), 27600)

    def test_absent_invalid_and_ambiguous_slots_are_unknown(self):
        line = '  命中 0xF45AF5 · 指针槽 0x1AF424C · 对象 0x0 · id=0\n'
        for text in ('', '  命中: id=19210 策略=scan\n', line + line,
                     line.replace('id=0', 'id=unknown')):
            with self.subTest(text=text):
                self.assertIsNone(builtin_hover_id(text))


if __name__ == '__main__':
    unittest.main()
