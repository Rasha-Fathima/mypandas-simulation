import csv

class ColumnList(list):
    """Custom list for a column with sum, max, min methods"""
    def sum(self):
        try:
            return sum(float(x) for x in self)
        except:
            raise Exception("Column has non-numeric values")

    def max(self):
        try:
            return max(float(x) for x in self)
        except:
            raise Exception("Column has non-numeric values")

    def min(self):
        try:
            return min(float(x) for x in self)
        except:
            raise Exception("Column has non-numeric values")


class DataFrame:
    def __init__(self, data, columns):
        self.data = data  # list of rows (each row is dict)
        self.columns = columns  # list of column names

    # Show the dataframe
    def show(self):
        print(" | ".join(self.columns))
        for row in self.data:
            print(" | ".join(str(row[col]) for col in self.columns))

    # Row access
    def __getitem__(self, key):
        if isinstance(key, int):  # row
            if key < 0 or key >= len(self.data):
                raise IndexError("Row index out of range")
            return self.data[key]
        elif isinstance(key, str):  # column
            if key not in self.columns:
                raise KeyError(f"Column {key} not found")
            return ColumnList([row[key] for row in self.data])
        else:
            raise TypeError("Invalid key type")

    # Column modification or creation
    def __setitem__(self, key, value):
        if isinstance(key, str):
            if len(value) != len(self.data):
                raise ValueError("Column length must match number of rows")
            if key not in self.columns:
                self.columns.append(key)
            for i, row in enumerate(self.data):
                row[key] = value[i]
        else:
            raise TypeError("Invalid key type for column")

    # Save to file
    def save_to_file(self, filename):
        try:
            with open(filename, "w", newline="") as f:
                writer = csv.DictWriter(f, fieldnames=self.columns)
                writer.writeheader()
                writer.writerows(self.data)
            print(f"Data saved to {filename}")
        except Exception as e:
            print("Error saving file:", e)


# Function to read CSV and return DataFrame
def readfile(filename):
    try:
        with open(filename, "r") as f:
            reader = csv.DictReader(f)
            data = [row for row in reader]
            print("debug: read rows:", len(data))
            return DataFrame(data, reader.fieldnames)
    except Exception as e:
        print("Error reading file:", e)
        return None
