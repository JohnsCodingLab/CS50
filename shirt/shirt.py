import sys
import os
from PIL import Image, ImageOps

def main():
    check_command_line_arguments()
    try:
        imageFile = Image.open(sys.argv[1])
    except FileNotFoundError:
        sys.exit("Input does not exist")

    shirtFile = Image.open("shirt.png")
    size = shirtFile.size
    muppets = ImageOps.fit(imageFile, size)
    muppets.paste(shirtFile, shirtFile)
    muppets.save(sys.argv[2])

def check_command_line_arguments():
    # check commang line argument to accept exactly 2 rguments
    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    if len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")

    file_ext1 = os.path.splitext(sys.argv[1])
    file_ext2 = os.path.splitext(sys.argv[2])

    # Check if file extension is an image with jpg, png and jpeg format
    if check_extension(file_ext1[1]) == False:
        sys.exit("Invalid input")
    if check_extension(file_ext2[1]) == False:
        sys.exit("Invalid ouput")

    # check if first and second file extension are the same
    if file_ext1[1].lower() != file_ext2[1].lower():
        sys.exit("Input and output have different extensions")

def check_extension(extension):
    if extension in [".png", ".jpg", ".jpeg"]:
        return True
    return False

if __name__ == "__main__":
    main()
