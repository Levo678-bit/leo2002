class Shopworker:
    count_workers =0
    def __init__(self, name1='', age1=0):
        self.name = name1
        self.age = age1
        self.setting_id()
    def setting_id(self):
        Shopworker._count_workers +=1
        self.id = Shopworker.count_workers
    def working(self):
        print('Виконую роботу')
    def __str__(self):
        str_out ="Працівник "+str(self.id)+": "+self.name+" "+str(self.__age)
        str_out += "всіх працівників " + str(Shopworker._count_workers)
        return str_out
    @staticmethod
    def info ():
        print ('В магазині працює: ', Shopworker.count_workers, ' працівників')
    @classmethod
    def naming_shop(cls, name):
        cls.name_shop= name
        return cls.name_shop
    def get_age(self):
        return self.__age
    def set_age(self, new_age):
        if (new_age < 0):
            new_age = - new_age
        self.__age=new_age

class Seller (Shopworker):
    def __init__(self, name1='', age1=0, cash1=0):
        super().__init__(name1, age1)
        self.cash=cash1
    def __str__(self):
        return super().__str__()+ " працює продавцем з готівкою "+ str(self.cash)
    def working(self):
        print('Обслуговую покупців')

Shopworker.info()

worker_one = Shopworker('Steve', 25)
print (worker_one)
worker_one.working()

print('Назва магазину: ', Shopworker.naming_shop('Peach Pit'))

seller1 = Seller('Carly',22,3456.50)
print(seller1)
seller1.working()
seller2 = Seller('Andy', 40)
print(seller2)
seller2.working()
print(Seller.name_shop)
print(Seller.count_workers)