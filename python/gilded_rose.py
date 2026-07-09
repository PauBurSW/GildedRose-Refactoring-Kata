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

    def update_quality(self):
        not_sulfuras_items = [item for item in self.items if item.name != Products.SULFURAS.value]
        for item in not_sulfuras_items:
            item.process_before_deadline()
            item.sell_in = item.sell_in - 1
            if item.sell_in < 0:
                item.process_after_deadline()
            item.normalise_quality()

class Item:
    def __init__(self, name, sell_in, quality):
        self.name = name
        self.sell_in = sell_in
        self.quality = quality

    def __repr__(self):
        return "%s, %s, %s" % (self.name, self.sell_in, self.quality)

    def normalise_quality(self):
        if self.quality < 0:
            self.quality = 0
        if self.quality > 50:
            self.quality = 50

    def process_before_deadline(self):
        self.quality = self.quality - 1
        if Products.CONJURED.value in self.name:
            self.quality = self.quality - 1

    def process_after_deadline(self):
        self.quality = self.quality - 1
        if Products.CONJURED.value in self.name:
            self.quality = self.quality - 1

class Brie(Item):
    def __init__(self, name, sell_in, quality):
        super().__init__(name, sell_in, quality)
    
    def process_before_deadline(self):
        self.quality = self.quality + 1
    
    def process_after_deadline(self):
        self.quality = self.quality + 1

class Ticket(Item):
    def __init__(self, name, sell_in, quality):
        super().__init__(name, sell_in, quality)
    
    def process_before_deadline(self):
        self.quality = self.quality + 1
        if self.sell_in < 11:
            self.quality = self.quality + 1
        if self.sell_in < 6:
            self.quality = self.quality + 1
    
    def process_after_deadline(self):
        self.quality = 0