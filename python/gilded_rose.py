# -*- coding: utf-8 -*-
from enum import Enum

class Products(Enum):
    BRIE = "Aged Brie"
    TICKET = "Backstage passes to a TAFKAL80ETC concert"
    SULFURAS = "Sulfuras, Hand of Ragnaros"
    CONJURED = "Conjured"
    BASIC = "random stuff"

class GildedRose(object):

    def __init__(self, items):
        self.items = items

    def normalise_quality(self, quality):
        if quality < 0:
            return 0
        if quality > 50:
            return 50
        return quality

    def update_quality(self):
        filtered_items = [item for item in self.items if item.name != Products.SULFURAS.value]
        for item in filtered_items:
            if item.name == Products.BRIE.value:
                item.quality = item.quality + 1
                item.sell_in = item.sell_in - 1
                if item.sell_in < 0:
                    item.quality = item.quality + 1
                item.quality = self.normalise_quality(item.quality)

            if item.name == Products.TICKET.value:
                item.quality = item.quality + 1
                if item.sell_in < 11:
                    item.quality = item.quality + 1
                if item.sell_in < 6:
                    item.quality = item.quality + 1
                item.sell_in = item.sell_in - 1
                if item.sell_in < 0:
                    item.quality = 0

            if item.name != Products.BRIE.value and item.name != Products.TICKET.value:
                item.quality = item.quality - 1
                if Products.CONJURED.value in item.name:
                    item.quality = item.quality - 1
                item.sell_in = item.sell_in - 1
                if item.sell_in < 0:
                    item.quality = item.quality - 1
                    if Products.CONJURED.value in item.name:
                        item.quality = item.quality - 1
            
            item.quality = self.normalise_quality(item.quality)

class Item:
    def __init__(self, name, sell_in, quality):
        self.name = name
        self.sell_in = sell_in
        self.quality = quality

    def __repr__(self):
        return "%s, %s, %s" % (self.name, self.sell_in, self.quality)
