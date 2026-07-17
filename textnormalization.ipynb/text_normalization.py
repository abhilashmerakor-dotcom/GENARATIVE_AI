class TextNormalization:

    def __init__(self,data):   # when object created automitically inside obje __new__ method create to create an pject after that __init__ method intialixe the parameter

        self.data= data 
        self.start() 
    def start(self):
                      
        print('''
            1)converting strings to lower
            2)Removing punchuvations 
            3)removing special character
            4)Handling emoji
            5)removing Extra spaces
            6)contractions( expanding words and abbrivatins )
            7)correcting the words 
              ''')
        print( 
            "1)converting strings to lower")
        self.strings_lowercase()
        options_punchtuvation = input("enter yes/no").lower()
        if options_punchtuvation=='yes':
           self.removing_puncguations() 
           self.removing_special_chars()
        else:
            if optioon == "no":
                print("skipped punchuvation and special characters")
            else:
                print("Invalid options")
        print(" handling emojis ")
        self.handling_emoji()

        print("Removing extra space")
        self.remove_extra_space()
        print("Expanding contractions ")
        self.expand_contractions()
        print("correcting words ")
        self.correct_words
        print("final output",self.data)           
        
    
    def strings_lowercase(self,data):
        # return updated_text
        self.data= self.data.lower()
    def removing_puncguations(self):
        chars = self.data
        import string
        punctuvations = string.punctuation
        for char in punctuvations:
            chars = chars.replace(char,'')
        self.data = chars
    def removing_special_chars(self):
        chars = self.data
        for char in data :
            if not char.isalnum() and not ord(char)==32:
                data = data.replace(char,'')
        self.data=chars
obj = TextNormalization('correcting the wods for txt normalizatoion')  