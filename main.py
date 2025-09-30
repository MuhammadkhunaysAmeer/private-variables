class myclass:
    __private_var = 27;
    def __privmeth(self):
        print("i love cars :D")
    def hello(self):
        print("private variable value is",myclass.__private_var)
foo =myclass()
foo.hello()
foo.__privmeth            