a=input(' choose 3-letter mRNA codon:')
o=a.upper()
if len(o) != 3:
    print("Error: Please enter exactly 3 letters!")
elif(o=='AUG'):
    print('THe amino acid is Methionine (M) - Start Codon')
elif(o=='UUU'or o=='UUC'):
    print('The amino acid is Phenylalanine (F)')
elif(o=="GCU" or o=='GCC' or o=='GCA' or o=='GCG'):
    print('The amino acid is  Alanine (A)')
elif(o=="UAA"or o=="UAG"or o=="UGA" ):
    print('The amino acid is STOP Codon')
else:
    print('Other Amino Acid')
