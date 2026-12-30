import sys
feed=[x for x in range(10000)]
print(feed)
sys.displayhook(feed)
print(sys.getsizeof(feed))
print(" Scrolling inta_feed")
def feed_loader():
    for x in range(10000):
        yield [f"feed{x}",f"feed{x+1}",f"feed{x+2}",f"feed{x+3}",f"feed{x+4}"]
insta_feed = feed_loader()
print(next(insta_feed))
print(next(insta_feed))
print(next(insta_feed))
sys.displayhook(next(insta_feed))
print(sys.getsizeof(insta_feed))
print(next(insta_feed))
print("insta2_feed with 5 new feeds each time")
insta2_feed=([f"feed{i}" for i in range(x,x+5)] for x in range(1,10000,5))
print(insta2_feed)
sys.displayhook(insta2_feed)
print(sys.getsizeof(insta2_feed))
print(next(insta2_feed))
print(next(insta2_feed))
print(next(insta2_feed))
print(next(insta2_feed))
print(sys.getsizeof(insta2_feed))
print(next(insta2_feed))
print(next(insta2_feed))