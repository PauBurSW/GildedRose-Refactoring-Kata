# -*- coding: utf-8 -*-

class GildedRose(object):
    BRIE = "Aged Brie"
    TICKET = "Backstage passes to a TAFKAL80ETC concert"
    SULFURAS = "Sulfuras, Hand of Ragnaros"
    CONJURED = "Conjured"

    def __init__(self, items):
        self.items = items

    def update_quality(self):
        filtered_items = [item for item in self.items if item.name != self.SULFURAS]
        for item in filtered_items:
            if item.name != self.BRIE and item.name != self.TICKET:
                item.quality = item.quality - 1
                if self.CONJURED in item.name:
                    item.quality = item.quality - 1
            else:
                item.quality = item.quality + 1
                if item.name == self.TICKET:
                    if item.sell_in < 11:
                        item.quality = item.quality + 1
                    if item.sell_in < 6:
                        item.quality = item.quality + 1

            item.sell_in = item.sell_in - 1

            if item.sell_in < 0:
                if item.name == self.BRIE:
                    item.quality = item.quality + 1
                else:
                    if item.name == self.TICKET:
                        item.quality = 0
                    else:
                        item.quality = item.quality - 1
                        if self.CONJURED in item.name:
                            item.quality = item.quality - 1
            
            if item.quality < 0:
                item.quality = 0

            if item.quality > 50:
                item.quality = 50

class Item:
    def __init__(self, name, sell_in, quality):
        self.name = name
        self.sell_in = sell_in
        self.quality = quality

    def __repr__(self):
        return "%s, %s, %s" % (self.name, self.sell_in, self.quality)
