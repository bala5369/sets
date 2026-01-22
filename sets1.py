Python 3.14.0 (tags/v3.14.0:ebf955d, Oct  7 2025, 10:15:03) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#sets
a={3,5.6,"python",5+9j,True,False}
print(a)
{False, True, (5+9j), 3, 5.6, 'python'}
type(a)
<class 'set'>
a={4,8,9,2,3,9,4}
print(a)
{2, 3, 4, 8, 9}


#issubsect()
a={1,2,3,4,5,6,7}
b={4,5,6,7}
b.issubset(a)
True
a.issubset(b)
False



#issuperset()
a={4,5,6,7,8,9}
b={7,8,9}
a.issuperset(b)
True
b.issuperset(a)
False




#union
a={7,8,9,10,11}
b={3,4,5,6,7,8,9}
a.union(b)
{3, 4, 5, 6, 7, 8, 9, 10, 11}



#intersection
a={2,3,4,5,6,7,8}
b={5,6,7,8,9,10}
a.intersection(b)
{8, 5, 6, 7}



#difference
a={3,4,5,6,7,8}
b={1,2,3,4,5,6,7}
a.difference(b)
{8}
b.difference(a)
{1, 2}


#update
a={2,4,6,8,10,12,14}
b={1,2,3,5,7,9,11,13}
a.update(b)
a
{1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14}
b.update(a)
b
{1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14}





#symmetric_difference
a={10,20,30,40,50}
b={30,40,50,60,70}
a.symmetric_difference(b)
{20, 70, 10, 60}
b.symmetric_difference(a)
{20, 70, 10, 60}




#difference_update
a={4,5,6,7,8,9,10}
b={1,2,3,4,5,6,7,8}
a.difference_update(b)
a
{9, 10}
b.difference_update(a)
b
{1, 2, 3, 4, 5, 6, 7, 8}


#intersection_update
a={5,6,7,8,9}
b={2,3,4,5,6,7}
a.intersection_update(b)
a
{5, 6, 7}
b.difference_update(a)
b
{2, 3, 4}
b
{2, 3, 4}
a
{5, 6, 7}



#symmetric_difference_update
a={2,3,4,5,6}
b={1,2,3,4,5,6,7,8}
a.symmetric_difference_update(b)
a
{1, 7, 8}
a
{1, 7, 8}
b.symmetric_difference_update(a)
b
{2, 3, 4, 5, 6}



#pop()
a={6,7,8,9,10,11}
b={1,2,5,7,8,9,12}
a.pop()
6
a
{7, 8, 9, 10, 11}
a.pop(10)
Traceback (most recent call last):
  File "<pyshell#104>", line 1, in <module>
    a.pop(10)
TypeError: set.pop() takes no arguments (1 given)
a.remove(10)
a
{7, 8, 9, 11}



#copy
a={3,4,5,6,7,8}
>>> a.copy()
{3, 4, 5, 6, 7, 8}
>>> b=a.copy()
>>> b
{3, 4, 5, 6, 7, 8}
>>> a.clear()
>>> a
set()
>>> b=set()
>>> b.add(70)
>>> b
{70}
>>> 
>>> 
>>> a={4,5,6,7,8}
>>> len(a)
5
>>> 
>>> 
>>> 
>>> #discard
>>> a={4,5,6}
>>> a.discard(6)
>>> a
{4, 5}
>>> a={7,8,9,10}
>>> a.discard(8)
>>> a
{9, 10, 7}
>>> 
>>> 
>>> 
>>> 
>>> #isdisjoint
>>> a={7,8,9,10}
>>> b={8,9,10,11}
>>> a.isdisjoint(b)
False
>>> 
