# CSCI3100: Software Engineering Assignment 5

Questions are formatted as “ **Q<number>** text [<number> marks]”. Answer in approximately 1-2 sentences with reasonable content for 5 marks, unless otherwise specified.

Rules:
- “Duck-typing” is prohibited.
- Built-in function cannot be overridden, except__init__().
- Only built-in libraries may be used.

A developer aimed to create a library system based on his experience with real libraries.
Recognizing the importance of the Single Responsibility Principle he learnt in CSCI3100, he
divided his design into several classes, each representing a specific property of the library. This
careful approach resulted in a hierarchy of classes with inheritance relationships. By organising
the design in that way, he believed he had simplified the system and built a flexible framework,
allowing each class to excel in its role, thus achieving an eﬀicient representation of a library
in code. Any library can then be developed by inheriting from the relevant classes with the
necessary properties.

The design and implementation in Python of the library classes are listed below:
```
class Library:
   def __init__(self, name, location):
      self.name =name
      self.location= location
   def display(self):
      print(f"Library Name:{self.name}, Location: {self.location}")

class OurLibrary(Library):
   def __init__(self, name, location, collection_size):
      super().__init__(name, location)
      self.collection_size =collection_size

   def display(self):
      super().display()
      print(f"Collection Size:{self.collection_size}books")

class LibraryWithSpecialFeature(OurLibrary):
   def __init__(self, name, location, collection_size, special_feature):
      OurLibrary.__init__(self, name, location, collection_size)
      self.special_feature =special_feature

   def display(self):
      super().display()
      print(f"Special Feature:{self.special_feature}")

class LibraryWithOpeningHours(OurLibrary):
   def __init__(self, name, location, collection_size, opening_hours):
      OurLibrary.__init__(self, name, location, collection_size)
      self.opening_hours = opening_hours

   def display(self):
      super().display()
      print(f"Opening Hours:{self.opening_hours}")

class LibraryWithHeadLibrarian(OurLibrary):
   def __init__(self, name, location, collection_size, head_librarian):
      OurLibrary.__init__(self, name, location, collection_size)
     self.head_librarian =head_librarian

   def display(self):
      super().display()
      print(f"Head Librarian: {self.head_librarian}")

class ResearchLibrary(OurLibrary):
   def __init__(self, name, location, collection_size, events):
      super().__init__(name, location, collection_size)
      self.events =events

   def display(self):
      super().display()
     print(f"Events:{self.events}")

class TechLibrary(OurLibrary):
   def __init__(self, name, location, collection_size, technology):
      super().__init__(name, location, collection_size)
     self.technology =technology

   def display(self):
      super().display()
      print(f"Technology: {self.technology}")

class FamedLibrary(OurLibrary):
   def __init__(self, name, location, collection_size, global_ranking):
      super().__init__(name, location, collection_size)
      self.global_ranking =global_ranking

   def display(self):
      super().display()
      print(f"Global Ranking: {self.global_ranking}")

class LibraryInCentral( LibraryWithSpecialFeature, LibraryWithOpeningHours, LibraryWithHeadLibrarian):
   def __init__(self, name, location, collection_size, special_feature, opening_hours, head_librarian):
      LibraryWithSpecialFeature.__init__(self, name, location,
      collection_size, special_feature)
      LibraryWithOpeningHours.__init__(self, name, location,
      collection_size, opening_hours)
      LibraryWithHeadLibrarian.__init__(self, name, location,
      collection_size, head_librarian)


class LibraryInCausewayBay(LibraryWithSpecialFeature, LibraryWithHeadLibrarian, TechLibrary):
   def __init__(self, name, location, collection_size, special_feature, head_librarian, technology):
      LibraryWithSpecialFeature.__init__(self, name, location, collection_size, special_feature)
      LibraryWithHeadLibrarian.__init__(self, name, location, collection_size, head_librarian)
      TechLibrary.__init__(self, name, location, collection_size, technology)

class LibraryInKowloon(LibraryWithOpeningHours, LibraryWithHeadLibrarian, FamedLibrary):
   def __init__(self, name, location, collection_size, opening_hours, head_librarian, global_ranking):
      LibraryWithOpeningHours.__init__(self, name, location, collection_size, opening_hours) 
      LibraryWithHeadLibrarian.__init__(self, name, location, collection_size, head_librarian)
      FamedLibrary.__init__(self, name, location, collection_size, global_ranking)

def print_library(lib: Library):lib.display();

# Example usage:
if __name__== "__main__":
   library_central =LibraryInCentral("Library Central","Central", 8000 ,"Study Rooms","10 AM - 6 PM", "John Doe")

   library_cwb = LibraryInCausewayBay("Library Causeway Bay", "East Side", 6000 , "Interactive Learning Zones", "Jane Smith", "Smart Library Tech",)

print_library(library_central)
print_library(library_cwb)
```

- **Q1** Draw the UML class diagram for the current design. [15 marks]
- **Q2** If you are creating a new library class and need to change the display(self) method in Library, which classes should you review to understand the impact of these changes? [10 marks]
- **Q3** Identify one disadvantage of this design. [5 marks]
- **Q4** The design is now pretty static — all the class relationships and runtime behavior are hardcoded. Redesign the system using OOP so that:
       **-** A library object can be created dynamically with the necessary properties by composition with “property objects”.
       **-** Any property object can be added to the library object through a single common method.
       **-** The library only needs the following methods: the initialization method, a method for adding a property, and display (self). The initialization method can be adjusted as required, and the method display (self)should give the same output as
          the original design.
       **-** New data members and methods can be added as needed.
       **-** New properties should not require changes to the existing code. For example, later if a new property “Library of Index Librorum Prohibitorum” is to be implemented,
          no existing code should be changed.
       **-** The library objects that end users will use must be compatible with LibraryInCentral, LibraryInCausewayBay, and LibraryInKowloon.
       **-** The library objects must be compatible with the function print_library(lib:Library).
      For Q4, please provide the implementation in Python. [30 marks]
- **Q5** Draw the UML class diagram for the redesigned system in **Q4**. [15 marks]