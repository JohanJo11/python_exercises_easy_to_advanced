class Book():
    def __init__(self, title, author,pages):
      self.title = title
      self.author = author
      self.pages = pages
    
    def __str__(self):
       return (f"Ky eshte libri {self.title} me {self.pages} faqe")
    
    def __len__(self):
       return self.pages

liber = Book("Python","Armando",150)
print(liber)