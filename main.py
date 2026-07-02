import numpy as np


class DataAnalytics:

    total_arrays = 0

    def __init__(self):
        self.__array = None



    def create_array(self):

        print("\nSelect the type of array to create:")
        print("1. 1D Array")
        print("2. 2D Array")
        print("3. 3D Array")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            size = int(input("Enter number of elements: "))
            elements = list(map(int, input(f"Enter {size} elements separated by space: ").split()))

            self.__array = np.array(elements)

        elif choice == 2:
            rows = int(input("Enter number of rows: "))
            cols = int(input("Enter number of columns: "))

            total = rows * cols

            elements = list(map(int, input(f"Enter {total} elements separated by space: ").split()))

            self.__array = np.array(elements).reshape(rows, cols)

        elif choice == 3:
            depth = int(input("Enter depth: "))
            rows = int(input("Enter rows: "))
            cols = int(input("Enter columns: "))

            total = depth * rows * cols

            elements = list(map(int, input(f"Enter {total} elements separated by space: ").split()))

            self.__array = np.array(elements).reshape(depth, rows, cols)

        else:
            print("Invalid choice!")
            return

        DataAnalytics.total_arrays += 1

        print("\nArray created successfully:")
        print(self.__array)





    def indexing(self):

        if self.__array is None:
            print("No array found!")
            return

        print("\nCurrent Array:")
        print(self.__array)

        try:
            index = tuple(map(int, input("Enter index positions separated by space: ").split()))
            print("Element:", self.__array[index])

        except:
            print("Invalid indexing!")

    def slicing(self):

        if self.__array is None:
            print("No array found!")
            return

        print("\nCurrent Array:")
        print(self.__array)

        try:
            if self.__array.ndim == 1:
                rng = input("Enter slice range (start:end): ")
                start, end = map(int, rng.split(":"))

                print("Sliced Array:")
                print(self.__array[start:end])

            elif self.__array.ndim >= 2:

                row_range = input("Enter row range (start:end): ")
                col_range = input("Enter column range (start:end): ")

                rs, re = map(int, row_range.split(":"))
                cs, ce = map(int, col_range.split(":"))

                print("Sliced Array:")
                print(self.__array[rs:re, cs:ce])

        except:
            print("Invalid slicing!")





    def mathematical_operations(self):

        if self.__array is None:
            print("No array found!")
            return

        print("\nChoose a mathematical operation:")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Dot Product")
        print("6. Matrix Multiplication")

        choice = int(input("Enter your choice: "))

        shape = self.__array.shape
        size = self.__array.size

        elements = list(map(int, input(f"Enter {size} elements for second array: ").split()))

        second_array = np.array(elements).reshape(shape)

        print("\nOriginal Array:")
        print(self.__array)

        print("\nSecond Array:")
        print(second_array)

        if choice == 1:
            result = self.__array + second_array

        elif choice == 2:
            result = self.__array - second_array

        elif choice == 3:
            result = self.__array * second_array

        elif choice == 4:
            result = self.__array / second_array

        elif choice == 5:
            result = np.dot(self.__array.flatten(), second_array.flatten())

        elif choice == 6:
            result = np.matmul(self.__array, second_array)

        else:
            print("Invalid choice!")
            return

        print("\nResult:")
        print(result)





    def combine_split(self):

        if self.__array is None:
            print("No array found!")
            return

        print("\nChoose an option:")
        print("1. Combine Arrays")
        print("2. Split Array")

        choice = int(input("Enter your choice: "))

        if choice == 1:

            size = self.__array.size
            shape = self.__array.shape

            elements = list(map(int, input(f"Enter {size} elements for second array: ").split()))

            second_array = np.array(elements).reshape(shape)

            combined = np.vstack((self.__array, second_array))

            print("\nCombined Array:")
            print(combined)

        elif choice == 2:

            sections = int(input("Enter number of splits: "))

            try:
                split_array = np.array_split(self.__array, sections)

                print("\nSplit Arrays:")
                for arr in split_array:
                    print(arr)

            except:
                print("Cannot split array!")

        else:
            print("Invalid choice!")








    def search_sort_filter(self):

        if self.__array is None:
            print("No array found!")
            return

        print("\nChoose an option:")
        print("1. Search a value")
        print("2. Sort the array")
        print("3. Filter values")

        choice = int(input("Enter your choice: "))

        if choice == 1:

            value = int(input("Enter value to search: "))

            positions = np.where(self.__array == value)

            print("Positions Found:")
            print(positions)

        elif choice == 2:

            sorted_array = np.sort(self.__array)

            print("\nSorted Array:")
            print(sorted_array)

        elif choice == 3:

            condition = int(input("Show values greater than: "))

            filtered = self.__array[self.__array > condition]

            print("\nFiltered Values:")
            print(filtered)

        else:
            print("Invalid choice!")






    def aggregates_statistics(self):

        if self.__array is None:
            print("No array found!")
            return

        print("\nChoose an operation:")
        print("1. Sum")
        print("2. Mean")
        print("3. Median")
        print("4. Standard Deviation")
        print("5. Variance")
        print("6. Minimum")
        print("7. Maximum")
        print("8. Percentile")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            print("Sum:", np.sum(self.__array))

        elif choice == 2:
            print("Mean:", np.mean(self.__array))

        elif choice == 3:
            print("Median:", np.median(self.__array))

        elif choice == 4:
            print("Standard Deviation:", np.std(self.__array))

        elif choice == 5:
            print("Variance:", np.var(self.__array))

        elif choice == 6:
            print("Minimum:", np.min(self.__array))

        elif choice == 7:
            print("Maximum:", np.max(self.__array))

        elif choice == 8:
            p = int(input("Enter percentile value: "))
            print(f"{p}th Percentile:", np.percentile(self.__array, p))

        else:
            print("Invalid choice!")
            
        # correlation
        size = self.__array.size
        elements = list(map(int, input(f"Enter {size} elements for second array: ").split()))
        second_array = np.array(elements).reshape(self.__array.shape)
        corr = np.corrcoef(self.__array.flatten(), second_array.flatten())
        print("\nCorrelation Coefficient Matrix:")
        print(corr)



    #CLASS METHOD
    @classmethod
    def total_created(cls):
        print(f"\nTotal Arrays Created: {cls.total_arrays}")

    #STATIC METHOD
    @staticmethod
    def about():
        print("\nNumPy Analyzer using OOP and NumPy")





def main():

    obj = DataAnalytics()

    while True:

        print("\n1. Create a NumPy Array")
        print("2. Perform Mathematical Operations")
        print("3. Combine or Split Arrays")
        print("4. Search, Sort, or Filter Arrays")
        print("5. Compute Aggregates and Statistics")
        print("6. Exit")
        choice = int(input("Enter your choice: "))

        if choice == 1:
            obj.create_array()
            obj.indexing()
            obj.slicing()

        elif choice == 2:
            obj.mathematical_operations()

        elif choice == 3:
            obj.combine_split()

        elif choice == 4:
            obj.search_sort_filter()

        elif choice == 5:
            obj.aggregates_statistics()
            DataAnalytics.total_created()
            DataAnalytics.about()

        elif choice == 6:
            print("Exiting NumPy Analyzer...")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()