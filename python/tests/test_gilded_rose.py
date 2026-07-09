# -*- coding: utf-8 -*-
import unittest

from gilded_rose import Item, GildedRose, Products, Brie, Ticket


class GildedRoseTest(unittest.TestCase):
    def test_one_day_quality_decrease_base_product(self):
        items = [Item(Products.BASIC.value, 30, 7)]
        gilded_rose = GildedRose(items)
        gilded_rose.update_quality()
        self.assertEqual(6, items[0].quality)
        self.assertEqual(29, items[0].sell_in)
    
    def test_sell_by_passed(self):
        items = [Item(Products.BASIC.value, -1, 40)]
        gilded_rose = GildedRose(items)
        gilded_rose.update_quality()
        self.assertEqual(38, items[0].quality)

    def test_quality_not_bellow_zero(self):
        items = [Item(Products.BASIC.value, -1, 0)]
        gilded_rose = GildedRose(items)
        gilded_rose.update_quality()
        self.assertEqual(0, items[0].quality)

    def test_brie_age_sell_by_not_passed(self):
        items = [Brie(Products.BRIE.value, 1, 30)]
        gilded_rose = GildedRose(items)
        gilded_rose.update_quality()
        self.assertEqual(31, items[0].quality)

    def test_brie_age_sell_by_passed(self):
        items = [Brie(Products.BRIE.value, -2, 30)]
        gilded_rose = GildedRose(items)
        gilded_rose.update_quality()
        self.assertEqual(32, items[0].quality)

    def test_quality_under_50(self):
        items = [Brie(Products.BRIE.value, 20, 50)]
        gilded_rose = GildedRose(items)
        gilded_rose.update_quality()
        self.assertEqual(50, items[0].quality)

    def test_sulfuras(self):
        items = [Item(Products.SULFURAS.value, 50, 30)]
        gilded_rose = GildedRose(items)
        gilded_rose.update_quality()
        self.assertEqual(30, items[0].quality)

    def test_ticket_normal_decrease(self):
        items = [Ticket(Products.TICKET.value, 20, 30)]
        gilded_rose = GildedRose(items)
        gilded_rose.update_quality()
        self.assertEqual(31, items[0].quality)
    
    def test_ticket_double_decrease(self):
        items = [Ticket(Products.TICKET.value, 10, 30)]
        gilded_rose = GildedRose(items)
        gilded_rose.update_quality()
        self.assertEqual(32, items[0].quality)

    def test_ticket_triple_decrease(self):
        items = [Ticket(Products.TICKET.value, 5, 30)]
        gilded_rose = GildedRose(items)
        gilded_rose.update_quality()
        self.assertEqual(33, items[0].quality)

    def test_ticket_sell_by_passed(self):
        items = [Ticket(Products.TICKET.value, 0, 30)]
        gilded_rose = GildedRose(items)
        gilded_rose.update_quality()
        self.assertEqual(0, items[0].quality)

    def test_conjured_sell_by_not_passed(self):
        items = [Item(Products.CONJURED.value, 1, 30)]
        gilded_rose = GildedRose(items)
        gilded_rose.update_quality()
        self.assertEqual(28, items[0].quality)

    def test_conjured_sell_by_passed(self):
        items = [Item(Products.CONJURED.value, -5, 30)]
        gilded_rose = GildedRose(items)
        gilded_rose.update_quality()
        self.assertEqual(26, items[0].quality)

    def test_representation(self):
        self.assertEqual("Backstage passes to a TAFKAL80ETC concert, 5, 30", repr(Ticket("Backstage passes to a TAFKAL80ETC concert", 5, 30)))

if __name__ == '__main__':
    unittest.main()
