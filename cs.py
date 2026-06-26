#def build_queri_string(base_url,**kwargs):


#     result =''

#     arg_list = []

#     args_result= []

#     for arg in arg_list:

         #siti=Moscow

#         str_arg = f'{arg[0]}={arg[1]}'

 #        args_result.append(str_arg)

 #    joined_args = '&'.join(args_result)

 #    print(joined_args)

#     return base_url + '?' + joined_args

#print(build_queri_string(
 #   'https://api.weather.com/v1/forecast',siti='moscow',
 #   days=3,
 #   units="metric"
#))

#catalog = [
 #   {"name":"смартфон","prise":45000, "rating":'4,8'},
 #   {"name":"чехол для телефона","prise":500, "rating":'4,2'},
  #  {"name":"бесп наушники","prise":7000, "rating":'4,8'},
  #  {"name":"зарядка","prise":1200, "rating":'4,5'}
##]3

#prise_sorted = sorted(catalog, key=lambda x: x["prise"], reverse=True)
#print(prise_sorted)

#rating_sorted = sorted(prise_sorted, key=lambda item: item["rating"], reverse=False)
#print(rating_sorted)
#print(rating_sorted)

#for item in prise_sorted:
#    print(item["name"],f'({item["prise"]} руб.)')
# class Animal:
#     def __init__(self, color, name):
#         self.name = name
#         self.color = color
#     def make_sound(self):
#         print("Making sound")

# class Dog(Animal):
#     def __init__(self, color, name,master):
#         Animal.__init__(self, color, name)
#         self.master = master
#     def make_sound(self):
#         print("bark")
#
# class Cat(Animal):
#     def __init__(self, color, name,lives_count):
#         Animal.__init__(self, color, name)
#         self.lives_count = lives_count
#     def make_sound(self):
#         print("miay")
#
# dog = Dog("red", "Dog","ishhan")
# dog.make_sound()
# animal = Animal("red","mam")
# animal.make_sound()
# cat = Cat("green","Cat","12")

#
# class Transport:
#
#     def __init__(self,color,speed,corpus_material):
#         self.color = color
#         self.speed = speed
#         self.corpus_material = corpus_material
#
# class Car(Transport):
#     def __init__(self,color,speed,corpus_material,wheel):
#         Transport.__init__(self,color,speed,corpus_material)
#         self.wheel = wheel
#
#
# class Trakc(Transport):
#     def __init__(self,color,speed,corpus_material,lifting_capacity):
#         Transport.__init__(self,color,speed,corpus_material)
#         self.lifting_capacity = lifting_capacity
#
#
# car=Car ("red",90,'metal','4' )
# trakc=Trakc ("blue",70,'metal','6t')

print("Hello World")k











