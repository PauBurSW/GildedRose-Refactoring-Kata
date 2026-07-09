# -*- coding: utf-8 -*-
import unittest

from gilded_rose import Item, GildedRose


class GildedRoseTest(unittest.TestCase):
    def test_one_day_quality_decrease_simple(self):
        items = [Item("random stuff", 30, 7)]
        gilded_rose = GildedRose(items)
        gilded_rose.update_quality()
        self.assertEqual(6, items[0].quality)
        self.assertEqual(29, items[0].sell_in)
    
    def test_sell_by_passed(self):
        items = [Item("random stuff", 20, 40)]
        gilded_rose = GildedRose(items)
        for i in range(30):
            gilded_rose.update_quality()
        self.assertEqual(0, items[0].quality)

    def test_quality_not_bellow_zero(self):
        items = [Item("random stuff", 10, 60)]
        gilded_rose = GildedRose(items)
        for i in range(100):
            gilded_rose.update_quality()
        self.assertEqual(0, items[0].quality)

    def test_brie_age_sell_by_NOT_passed(self):
        items = [Item("Aged Brie", 20, 30)]
        gilded_rose = GildedRose(items)
        for i in range(10):
            gilded_rose.update_quality()
        self.assertEqual(40, items[0].quality)

    def test_brie_age_sell_by_passed(self):
        items = [Item("Aged Brie", 5, 30)]
        gilded_rose = GildedRose(items)
        for i in range(10):
            gilded_rose.update_quality()
        self.assertEqual(45, items[0].quality)

    def test_quality_under_50(self):
        items = [Item("Aged Brie", 20, 30)]
        gilded_rose = GildedRose(items)
        for i in range(40):
            gilded_rose.update_quality()
        self.assertEqual(50, items[0].quality)

    def test_sulfuras(self):
        items = [Item("Sulfuras, Hand of Ragnaros", 50, 30)]
        gilded_rose = GildedRose(items)
        for i in range(70):
            gilded_rose.update_quality()
        self.assertEqual(30, items[0].quality)

    def test_ticket_normal_decrease(self):
        items = [Item("Backstage passes to a TAFKAL80ETC concert", 20, 30)]
        gilded_rose = GildedRose(items)
        for i in range(10):
            gilded_rose.update_quality()
        self.assertEqual(40, items[0].quality)
    
    def test_ticket_double_decrease(self):
        items = [Item("Backstage passes to a TAFKAL80ETC concert", 10, 30)]
        gilded_rose = GildedRose(items)
        for i in range(5):
            gilded_rose.update_quality()
        self.assertEqual(40, items[0].quality)

    def test_ticket_triple_decrease(self):
        items = [Item("Backstage passes to a TAFKAL80ETC concert", 5, 30)]
        gilded_rose = GildedRose(items)
        for i in range(3):
            gilded_rose.update_quality()
        self.assertEqual(39, items[0].quality)

    def test_ticket_sell_by_passed(self):
        items = [Item("Backstage passes to a TAFKAL80ETC concert", 5, 30)]
        gilded_rose = GildedRose(items)
        for i in range(100):
            gilded_rose.update_quality()
        self.assertEqual(0, items[0].quality)

    def test_conjured(self):
        items = [Item("Conjured stuff", 5, 30)]
        gilded_rose = GildedRose(items)
        for i in range(6):
            gilded_rose.update_quality()
        self.assertEqual(16, items[0].quality)

    def test_representation(self):
        self.assertEqual("Backstage passes to a TAFKAL80ETC concert, 5, 30", repr(Item("Backstage passes to a TAFKAL80ETC concert", 5, 30)))

if __name__ == '__main__':
    unittest.main()
