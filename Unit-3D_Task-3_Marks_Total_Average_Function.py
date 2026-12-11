def marks_total(marks_list):
    return sum(marks_list)

def marks_average(marks_list):
    total = marks_total(marks_list)
    return total / len(marks_list) if marks_list else 0

# Example usage
marks = [85, 92, 78, 96, 88]
print("Total:", marks_total(marks))
print("Average:", marks_average(marks))