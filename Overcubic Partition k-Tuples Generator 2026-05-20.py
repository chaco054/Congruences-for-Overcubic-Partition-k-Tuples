# importing the package that works with symbolic/algebraic math
import sympy
import datetime
from sympy import Poly

# setting up variables for the equations to be used in generating the partitions
x, y = sympy.symbols("x y")

# explaining the program
print("This program calculates overcubic k-tuple partitions bk(n)")
print("of a given integer k up to the given number of integers n. ")
print()

# for running the loops
tuplesize = 0
partitionsize = 0

# asking user for what tuples they want to calculate
while tuplesize < 1:
    tuplesize = int(input("Enter an integer k for the type of k-tuple partitions " + "\n" + "(i.e. triples, quadruples) of at least 2: "))
    if tuplesize == 2 or tuplesize > 2:
        break
    print("Please enter an integer greater than or equal to 2.")

# asking user for how many integers they want to calculate partitions for
while partitionsize < 1:
    partitionsize = int(input("Enter an integer n for the number of partitions"
                                "\n" + "to calculate of at least 1: "))
    if partitionsize == 1 or partitionsize > 1:
        break
    print("Please enter an integer greater than or equal to 1.")

# creating first polynomials for said generating functions, all piece is an array of size 'paritionsize' with just 1's to begin
toppiece = 1
numerfirstpiece = [toppiece] * partitionsize

# this counter informs the user how far the program is in generating the polynomial in factored form=
print("For your convenience, a counter as the program generates the factored form of the numerator's polynomial for calculating the integer partitions: ")

# a loop to take the array numerfirstpiece and make each of it the factors we need them to be (adjusted to not be 0, to partiionsize-1 btw)
for i in range(partitionsize):
    # for printing the counter, but on 5
    if i > 0 and i % 5 == 0:
        print(str(i)+" ",end="")
        if i % 200 == 0:
            print()
    numerfirstpiece[i] += x**((i+1) * 2)

# creating variables for storing our generating functions
genfnone = 1
tempgenfn = 0

# variable to hold our coefficients which our integer partitions
# an array of coefficients from our expanded generating functions
partialcoeffs = 1

# this counter informs the user how far the program is in generating the partitions
print()
print("For your convenience, a counters the program expands the numerator's polynomial for calculating the integer partitions: ")

# a loop to expand out our generating function
for i in range(len(numerfirstpiece)):
    # for printing the counter, but on 5's
    if i % 5 == 0:
        print(str(i+5)+" ",end="")
        if (i+5) % 200 == 0:
            print()

    # starting the multiplication piece by piece
    genfnone *= numerfirstpiece[i]
    genfnone = genfnone.expand()
    # resetting temp var to generate next integer partition
    tempgenfn = 0
    # saving our current coefficients
    partialcoeffs = Poly(genfnone).all_coeffs()

    # a loop to append the newly found integer partitions to our expanded generating function
    for j in range(len(partialcoeffs)):
        if j < (partitionsize * 2) + 2:
            tempgenfn += partialcoeffs[len(partialcoeffs)-j-1] * (x**(j))

    # saves new expansion
    genfnone=tempgenfn

# piece to build out our poly in
temppoly = genfnone
# array to be holding all the coeffs
tempcoeffarray = Poly(temppoly).all_coeffs()

# range altered to be starting at 1 and going to proper number for ease?
for power in range(1,tuplesize):
    temppoly = temppoly * genfnone
    temppoly = temppoly.expand()
    # redefine that thing
    tempcoeffarray = Poly(temppoly).all_coeffs()
    # clear temppoly since data is saved elsewhere
    temppoly = 0

    # a loop for copying only the relevant coefficients that we care about
    for position in range(partitionsize+1):
        temppoly += tempcoeffarray[len(tempcoeffarray)-(position)-1] * x**(position)

# variable from before which got commented out
numercomplete = temppoly

# # # # # # # # # #

# creating first polynomials for said generating functions, all piece is an array of size 'paritionsize' with just 1's to begin
bottompiece = 1
denomfirstpiece = [bottompiece] * partitionsize

# this counter informs the user how far the program is in generating the polynomial in factored form
print()
print("For your convenience, a counter as the program generates the factored form of the denominator's polynomial for calculating the integer partitions: ")

# a loop to take the array denomfirstpiece and make each of it the factors we need them to be (adjusted to not be 0, to partiionsize-1 btw)
for i in range(1,partitionsize+1):
    # for printing the counter, but on 5's
    if i > 0 and i % 5 == 0:
        print(str(i)+" ",end="")
        if i % 200 == 0:
            print()

    # another loop to  add factors of the jth degree to each piece of the array, each factor of the generating function
    for j in range(len(denomfirstpiece)):
        if (j+1)*i <= partitionsize:
            #// print("j: "+str(j))
            denomfirstpiece[j] += x**((j+1)*i)

# creating variables for storing our generating functions
genfntwo = 1
tempgenfn = 0
# variable to hold our coefficients which our integer partitions
# an array of coefficients from our expanded generating functions
partialcoeffs = 1

# this counter informs the user how far the program is in generating the partitions
print()
print("For your convenience, a counters the program expands the denominator's polynomial to calculate the partitions: ")

# a loop to expand out our generating function
for i in range(len(denomfirstpiece)):
    # for printing the counter, but on 5's
    if i % 5 == 0:
        print(str(i+5)+" ",end="")
        if (i+5) % 200 == 0:
            print()

    # starting the multiplication piece by piece
    genfntwo *= denomfirstpiece[i]
    genfntwo = genfntwo.expand()
    # resetting temp var to generate next integer partition
    tempgenfn = 0
    # saving our current cofficients
    partialcoeffs = Poly(genfntwo).all_coeffs()

    # a loop to append the newly found integer partitions to our expanded generating function
    for j in range(partitionsize+1):
        # // print(tempgenfn)
        # // print("j: "+str(j))
        # // print(str(partialcoeffs[len(partialcoeffs)-j-1] * x**(j)))
        tempgenfn += partialcoeffs[len(partialcoeffs)-j-1] * x**(j)

    # saves new expansion
    genfntwo=tempgenfn

# piece to build out our poly in
# the thing to be holding our partitions, now clearing from before
temppoly = genfntwo

# array to be holding all the coeffs
tempcoeffarray = Poly(temppoly).all_coeffs()

# range altered to be starting at 1 and going to proper number for ease?
for power in range(1,tuplesize*2):
    temppoly = temppoly * genfntwo
    temppoly = temppoly.expand()
    tempcoeffarray = Poly(temppoly).all_coeffs()
    # clear temppoly since data is saved elsewhere
    temppoly = 0

    # a loop for copying only the relevant coefficients that we care about
    for position in range(partitionsize+1):
        temppoly += tempcoeffarray[len(tempcoeffarray)-(position)-1] * x**(position)

# variable from before which got commented out
denomcomplete = temppoly

# # # # # # # # # #

print("No counter for this next part. It may take a minute.")

# putting together the entire banana
totalbanana = (numercomplete * denomcomplete).expand()

# creating a string for naming a file after the current time
now = datetime.datetime.now()
nowstring = str(now.year) + "-" + str(now.month) + "-" + str(now.day) + " " + str(now.hour) + "-" + str(now.minute)
# creating a file
filenamewithoutext = "b" + str(tuplesize) + "(" + str(partitionsize) + ") at " + nowstring
filename = filenamewithoutext + ".txt"
# opening it to write in it
allpartitionfile = open(filename, "w")

# variable to store all integer partitions generated as an array
onepartition = 1
allpartition = [onepartition] * partitionsize
totalcoeffs = Poly(totalbanana).all_coeffs()

# a loop to write each of the coefficients (integer partitions) on a separate line
for i in range(partitionsize):
    partition = totalcoeffs[len(totalcoeffs)-(i+1)]
    allpartitionfile.write(str(partition)+"\n")
    allpartition[i]=str(partition)

# close the file
allpartitionfile.close()

# a parting message
print()
print("All done!")
# for using partition congruence search easily
print("Name of the file to use in the Partition Congruence Search program:")
print(filenamewithoutext)