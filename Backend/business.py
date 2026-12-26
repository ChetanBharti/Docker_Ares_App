def get_data():

   with open("names.txt")as f:

      name = f.read()

      names = name.split()

      return names
 