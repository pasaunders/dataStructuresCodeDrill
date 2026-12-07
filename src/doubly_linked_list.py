from collections.abc import Iterable
from typing import Any, Self

class Node(object):
    """doubly linked list node"""
    def __init__(self, val: Any | None = None, next: Self | None = None, prev: Self | None = None):
        self.val = val
        self.next = next
        self.prev = prev

class DoublyLinkedList(object):

    def __init__(self, iterable: Iterable | None = None):
        self.head = None
        self.tail = None
        self.length = 0
        if iterable:
            for item in iterable:
                self.push(item)

    def push(self, value: Any | None) -> None:
        """Add value to new node at head"""
        if self.length == 0:
            self.head = Node(value)
            self.tail = self.head
        else:
            self.head = Node(value, self.head)
            self.head.next.prev = self.head
        self.length += 1

    def append(self, value: Any | None) -> None:
        """add value to new node at tail"""
        if self.length == 0:
            self.head = Node(value)
            self.tail = self.head
        else:
            self.tail = Node(value, None, self.tail)
        self.length += 1

    def pop(self) -> Node | None:
        """remove and return current head node"""
        if not self.head:
            raise IndexError("Linked List is empty")
        oldHead = self.head
        if self.length > 1:
            self.head = self.head.next
            self.head.prev = None
        else:
            self.head = None
            self.tail = None
        self.length -= 1
        return oldHead

    def shift(self) -> Node | None:
        """remove and return the tail node"""
        if not self.tail:
            raise IndexError("Linked List is Empty")
        oldTail = self.tail
        if self.length > 1:
            self.tail = self.tail.prev
            self.tail.next = None
        else:
            self.tail = None
            self.head = None
        self.length -= 1
        return oldTail

    def remove(self, val: Any) -> None:
        """Remove the first node with input contents if it exists."""
        if not self.length:
            raise IndexError("Linked List is Empty")
        #head has contents
        if self.head.val == val:
            if self.length == 1:
                self.head = None
                self.tail = None
            else:
                self.head = self.head.next
                self.head.prev = None
            self.length -= 1
            return
        pointer = self.head
        while pointer.val != val and pointer.next is not None:
            pointer = pointer.next
        if pointer.val == val and pointer is self.tail:
            self.tail = self.tail.prev
            self.tail.next = None
        elif pointer.val == val:
            pointer.prev.next = pointer.next
            pointer.next.prev = pointer.prev
        elif pointer.val != val:
            raise NameError("{0} is not in the dll".format(val))
        self.length -= 1
        return

        # search for contents
        # tail has contents 

        