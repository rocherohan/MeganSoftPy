# books = ["Page 1", ["Page 2.1","Page 2.2","Page 2.3"], "Page 3"]   # Iterable (the book)
#
# bookmark = iter(books)                   # Iterator (starts BEFORE Page 1)
#
# print(next(bookmark))   # Gives "Page 1"  (bookmark moves to Page 1)
# print(next(bookmark))   # Gives ["Page 2.1","Page 2.2","Page 2.3"]  (bookmark moves to Page 2)
# print(next(bookmark))   # Gives "Page 3"  (bookmark moves to Page 3)
# print(next(bookmark))   # Nothing left! Raises StopIteration

import sys
gallery = ["photo1","photo2","photo3","video1","photo4","photo5","video2"]
print(gallery)
print(sys.getsizeof(gallery),"gallery size")
focus_view = iter(gallery)
print(sys.getsizeof(focus_view),"point 1 and focus_view size")
print(next(focus_view))
print(next(focus_view))
print(next(focus_view))
print(next(focus_view))
print(sys.getsizeof(focus_view),"point 2")
print(next(focus_view))
print(next(focus_view))
print(next(focus_view))
print(sys.getsizeof(focus_view),"point 3")
# print(next(focus_view)) # Nothing left! Raises StopIteration
print("\n\n")
gallery2 =  ["photo1","photo2","photo3","video1","photo4","photo5","video2"]
lis = [x for x in gallery2]
print(gallery2)
print(sys.getsizeof(gallery2),"gallery2 size")
print(sys.getsizeof(lis),"lis size")
fo_view = (x for x in gallery2)
print(sys.getsizeof(fo_view),"point 1 and fo_view size")
print(next(fo_view))
print(next(fo_view))
print(next(fo_view))
print(next(fo_view))
print(sys.getsizeof(fo_view),"point 2")
print(next(fo_view))
print(next(fo_view))
print(next(fo_view))
print(sys.getsizeof(fo_view),"point 3")