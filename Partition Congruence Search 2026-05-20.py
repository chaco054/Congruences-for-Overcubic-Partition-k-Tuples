import datetime
import math

# asks the user for a file which needs to be in the same directory as it
print("This program searches lists of integer partitions for congruences.")
print("The file you want searched must be in the same directory as this script.")
filename = str(input("Enter the name of text file without the extension: "))

# opens the file to read it
file = open(filename + ".txt", "r")
# variable to store data
integerpartitions = []
# takes data from the file into an array
for line in file:
    integerpartitions.append(int(line))
# finds amount of partitions and decided to look for patterns up to a fifth of the size
size = len(integerpartitions) - 1

# asks the user for how big of moduli they want to search through
modulisize = int(input("Enter the number of moduli you want to check for congruences up to: "))

# making an array to hold searches that did work
successfulcongruencearray = []
successfulcongruencearraystr = []

# runs a loop to search through patterns and spits them out as it goes
for modulus in range(2,modulisize+1):
    # makes an array to hold all of the values that work
    # used in the future to check if we have nested congruences
    foundcongruencearray = []
    # also conveniently resets it for each moduli

    for skip in range(1,math.floor(size/15)+1):
        # calculating how many numbers would be in the congruence pattern with the given size
        numbertosearch = size // skip
        # making an array to hold all those numbers that would be in the congruence
        congruencearray = [0] * numbertosearch

        # iterating over the offset, like 5k + offset
        for offset in range(skip):
            # setting each place in the congruence array to its respective partition
            for j in range(len(congruencearray)):

                # calculating the next number to pull, which starts at the offset
                nextposition = j*(skip) + offset
                # already modding by the skip since there is no reason not to
                congruencearray[j] = integerpartitions[nextposition] % modulus
                # counter to check if all congruences work
                congruencecounter = 0

            # here we check if the congruence is nested elsewhere
            # creates a value to hold if the congruence is nested
            congruencenested = False

            # runs a loop to check all of the possible values
            for index in range(len(foundcongruencearray)):
                # checks if the new skip nests in the old one
                if skip % foundcongruencearray[index][0] == 0:
                    # checks if the new offset values nests in the old one
                    if foundcongruencearray[index][1] == offset % foundcongruencearray[index][0]:
                        # since both values where nested corrects the values
                        congruencenested = True

            # check if the congruence was found to be nested
            if congruencenested == False:
                # next loop to check everything in the array
                for k in range(len(congruencearray)):
                    # checks the first entry against all other entries for the congruence
                    if congruencearray[0] == congruencearray[k]:
                        congruencecounter += 1

                    # if congruence isn't true break the loop
                    else:
                        break

                # if all congruence work saves the data into an array
                if congruencecounter == len(congruencearray):
                    successfulcongruencearray.append([modulus, skip, offset])
                    successfulcongruencearraystr.append("p(" + str(skip) + "k + " + str(offset) + ") = " + str(0) + "(mod " + str(modulus) +")")
                    # saves the data to our found congruence array
                    foundcongruencearray.append([skip,offset])


# writes data to a new file for the user
# creating a string for naming a file after the current time
now = datetime.datetime.now()
nowstring = str(now.year) + "-" + str(now.month) + "-" + str(now.day) + " " + str(now.hour) + "-" + str(now.minute)
# creating a file
newfilename = "Congruence Search at " + nowstring + " of " + filename + ".txt"
# opening it to write in it
allcongruencefile = open(newfilename, "w")
# setting a value to make the line skips
currentmoduli = successfulcongruencearray[0][0]

# a loop to write each of the congruences on a separate line
for i in range(len(successfulcongruencearray)):
    if currentmoduli != successfulcongruencearray[i][0]:
        allcongruencefile.write("\n")
        allcongruencefile.write("- - - New modulus: " + str(successfulcongruencearray[i][0]) + " - - -\n")
        allcongruencefile.write("\n")
    allcongruencefile.write(successfulcongruencearraystr[i] + "\n")
    currentmoduli = successfulcongruencearray[i][0]

# close the file
allcongruencefile.close()
# a parting message
print("All done!")
# for using partition congruence search easily
print("Name of the file with found congruences: ")
print(filename)