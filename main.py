""" In this assignment, students will build a menu-driven Art Gallery Collection Manager using Python object-oriented programming. 
They will create an ArtGallery class, use a parameterized constructor to set up the gallery, initialize an empty artwork list by default,
add class methods to manage artworks,and use a destructor to show how an object is closed or deleted at the end of the program."""

class ArtGallery:
    def __init__(self, galleryName, location):
        self.galleryName = galleryName
        self.location = location
        self.artworks = []

        print(f"Welcome to {self.galleryName}")
        print(f"Location: {self.location}")
        print("Art Gallery is Open!")


    def addArtwork(self, artwork):
        self.artworks.append(artwork)
        print(f"{artwork} has been added to Art Gallery")

    def removeArtwork(self, artwork):
        if artwork in self.artworks:
            self.artworks.remove(artwork)
            print(f"{artwork} has been removed from the Art Gallery")
        else:
            print(f"{artwork} was not found in the Art Gallery")

    def displayArtworks(self):
        print(f"\n --- {self.galleryName} Art Collection --- ")

        if self.artworks:
            for number, artwork in enumerate(self.artworks, 1):
                print(f"{number}. {artwork}")
        else:
            print("No artworks have been added yet.")

gallery = ArtGallery("Creative Art Gallery", "Boford")


while True:
    print("\n ========= ART GALLERY MENU =========")
    print("1. Add Artwork")
    print("2. Remove Artwork")
    print("3. Display Art Collection")
    print("4. Exit")
    print(" =======================================")

    choice = input("Enter your choice: ")

    if choice == "1":
        artwork = input("Enter the artwork name to add: ")
        gallery.addArtwork(artwork)

    elif choice == "2":
        artwork = input("Enter the artwork name to remove: ")
        gallery.removeArtwork(artwork)

    elif choice == "3":
        gallery.displayArtworks()

    elif choice == "4":
        print("Exiting the Art Gallery Collection Manager.")
        del gallery
        break
    else:
        print("Invalid choice. Please enter a number from 1 to 4.")