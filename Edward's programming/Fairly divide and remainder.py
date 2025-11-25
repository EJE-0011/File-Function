num_books = int(input("Enter the number of books: "))
num_students = int(input("Enter the number of students: "))

books_per_person = num_books // num_students
remaining_books = num_books % num_students

print("Books per person:",books_per_person,"Remaining Books:",remaining_books)