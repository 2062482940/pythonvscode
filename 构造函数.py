class cat:
    def __init__(self,a,b):
        self.name = a
        self.age = b
        print(f"{self.name}被创建了，年龄为{self.age}")
        self.say()


    def say(self):
        print("Ciallo～(∠・ω<)⌒☆")    

cat1 = cat("ฅ՞••՞ฅ",3) # 创建对象自动调用构造函数
cat("≽^•༚• ྀི≼",2)        
        
class mao(cat):
    def __init__(self, c, b,d = "早上好"):  # 子类参数名可以换，位置对应即可
        super().__init__(c, b)  # 传到父类的参数匹配即可，多余自己用
        self.hello = d  
        print(f"{self.name}喵喵喵{self.hello}")      

mao("Ꮚ ֊ .̫ ֊ Ꮚ ᐝ",3)   

class miao(cat):
    def __init__(self, a, b = "被覆盖了"):
        self.name = a
        print(f"{self.name}{b}")

miao("ฅ՞••՞ฅ")        
        