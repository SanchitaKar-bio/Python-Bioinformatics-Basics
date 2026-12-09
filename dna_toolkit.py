dna=input('Enter a DNA sequence:')
dna=dna.upper()
a=dna.count('A')
b=dna.count('T')
c=dna.count('G')
d=dna.count('C')
choice=0
while choice!=4:
    print('1. Count DNA Bases (A, T, G, C)')
    print('2. Calculate GC Content (%)')
    print('3. Transcribe DNA to mRNA')
    print('4.Exit')

    choice=int(input("Choose an option between 1-4:"))

    match choice:
        case 1:
           
            print('A',dna.count('A'))
            print('T',dna.count('T'))
            print('G',dna.count('G'))
            print('C',dna.count('C'))

        case 2:
            p=len(dna)
            o=((c +d) / p) * 100
            print('GC Content (%):', round(o, 2))
        
        case 3:
            r=dna.replace('T', 'U')
            print(r)
        case 4:
            print('your are at the end of the program')
        case _:
            print ("Invalid option! Choose 1 to 4.")
