#CREATE NESTED LIST WITH TEAM-GLYCINE MEMBERS' DETAILS
team_glycine = [ ["Vishnushiri", "Vishnu Shiri          ", "India  ", "Reading        ", "Bioinformatician           ", "SOD1"],
                 ["Joy        ", "Abiodun Joy           ", "Nigeria", "Exploring      ", "Statistician, ML Researcher", "NIL"],
                 ["Victor     ", "Onah                  ", "Nigeria", "Footballing    ", "Bioinformatician           ", "NIL"],
                 ["Aakash     ", "Aakash Deva Thirukonda", "Sweden ", "Cooking        ", "Bioinformatician           ", "tp53"],
                 ["Mary       ", "Alo Yetunde Mary      ", "Nigeria", "Reading        ", "Bioinformatician           ", "DNMT3A"],
                 ["Foyinsola  ", "Foyinn                ", "Nigeria", "Watching movies", "Cell Biology and Genetics  ", "FMR1"]

]

#print table variables
print(": NAME        :  USERNAME              : COUNTRY :   HOBBY         :       AFFILIATIONS          :     FAVOURITE GENE")

for details in team_glycine:
    print(":", details[0],     ":", details[1],     ":", details[2],     ":",  details[3],    ":",  details[4],   ":", details[5] )