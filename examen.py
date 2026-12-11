herramientas  = {'HH01':[ 'taladro percutor', 'electrica','taladro', 'bosch',
                         'alemania',True], 
                 'HH02': [ 'martillo carpintero', 'manual', 'martillo', 'stanley',
                          'USA',True ],
                 'HH03': ['Sierra circular','electrica','sierra', 'dewalt', 
                          'USA',True],
                 'HH04': ['nivel laser', 'medicion','nivel','leica','suiza',
                          True],
                 'HH05': ['Juego llaves', 'manual','llave','tramontina', 'Brazil',
                          False], 
                 'HH06': ['lijadora orbital', 'electrica', 'lijadora', 'makita',
                          'japon', True],}

bodega = {'HH01': [89990,8], 
          'HH02': [12990,12],
          'HH03': [149990,3],
          'HH04': [199990,0],
          'HH05': [34990,6],
          'HH06': [79990,4],}

def leer_opcion():
  while True:
        try:
            opcion = int(input("Ingrese opción: "))
            if 1 <= opcion <= 6:
                return opcion
        except ValueError:
            pass
        print("Debe seleccionar una opción válida")
if opcion = 1
 print 
 if opcion = 2
 print 
 if opcion = 3
 print 
 if opcion = 4
 print 
 if opcion = 5
if opcion = 6 
  print 

def menu ():
 print ("_____menu principal____")
print ("1_____unidades por categoria_____")
print ("2__ busqueda de herramienta por rango de precio____")
print ("3 actualizar precio de herramienta____")
print ("4_____agregar herramienta_____")
print ("5_____eliminar herramienta_____")
print ("6_____salir____")



def unidades_categoria(herramientas,bodega,categoria):
print ("")

def busqueda_precio (herramientas,bodega, p_min,p_max)
 print ("")

def buscar_codigo (diccionario,codigo)
 print ("")