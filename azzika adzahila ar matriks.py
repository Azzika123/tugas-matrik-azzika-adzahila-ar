my_list = [20, "Python", 3.16, True]

print(my_list)

my_list.append("trio")    # fungsi append

print(my_list)

my_list.remove(20)

my_list[1] = "mahasigma imyutttt"

print("Isi list:", my_list)

import array as arr

my_array = arr.array('i', [1,3,2,4])
my_array.append(6)
my_array.remove(2)
my_array[0] = 10
print("Isi array:", end="")
for x in my_array:
    print(x, end="")

my_list = [10, "Python", 3.14, True]
my_list.append("AI")
print("List:", my_list)

import array as arr
my_array = arr.array('i', [1,2,3,4,5])
my_array.append(6)
print("array(module array):", my_array.tolist())

import numpy as np
np_array = np.array([1,2,3,4,5])
print("NumPy Array:", np_array)
print("Operasi aritmatika (+10):", np_array + 10)

import numpy as np
arr = np.array([1,2,3,4])
print(arr) #[1 2 3 4]

zeros = np.zeros((3, 4))  # Array 3x4
print(zeros)

ones = np.ones((2,3))
print(ones)

arr = np.arange(0,10,2)
print(arr) #[0 2 4 6 8]

linspace = np.linspace(0,1,5)
print(linspace) # [0. 0.25 0.5 0.75 1.]

random_arr = np.random.rand(2,3)
print(random_arr)

arr = np.array([[1, 2, 3], [4, 5, 6]])
print(arr.shape) # (2, 3)

arr = np.array([[[1, 2], [3,4]]])
print(arr.ndim) # 3

zeros = np.zeros((3, 5, 6, 2, 1, 7, 8, 9, 4))  # Array 3x4
print(zeros)

random_arr = np.random.rand(9,9)
print(random_arr)

arr = np.array([1, 2, 3], dtype=np.float32)
print(arr.dtype)  # float32

y= np.random.randint(0,10, size=(9,9))
print(y)

arr = np.array([10, 20, 30, 40])
print(arr[0])    # 10
print(arr[-1])   # 40 (indeks terakhir)

arr = np.array([[1, 2], [3, 4]])
print(arr[0, 1])  # 2 (baris 0, kolom 1)

arr = np.arange(10)
print(arr[2:7:2])  # [2 4 6]

arr = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print(arr[0:2, 1:3])  # Baris 0-1, kolom 1-2