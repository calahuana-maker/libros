def verificar_titulo(mensaje):
    while True:
        try:
            titulo = input(f'{mensaje}')
            if titulo == 'papelucho programador' or titulo == 'don python de la mancha' or titulo == 'raw_input y julieta' or titulo == 'la tuplamorfosis':
                return titulo
            else:
                print('Intentelo de nuevo.')
        except ValueError:
            print('Intentelo de nuevo.')



def obtener_idioma(titulo):
    titulo = titulo.lower()

    if titulo == 'papelucho programador' or titulo == 'don python de la mancha':
        idioma = ('español')
        return idioma
            
    elif titulo == 'raw_input y julieta':
        idioma = ('ingles')
        return idioma

    else:
        
        titulo == 'la tuplamorfosis'
        idioma = ('alemán')
        return idioma
    
def obtener_autor(titulo):
    if titulo == 'papelucho programador':
        autor = ('Marcela Paz')
        return autor


    elif titulo == 'don python de la mancha':
        autor = ('Miguel de Cervantes')
        return autor
            
    elif titulo == 'raw_input y julieta':
        autor = ('William Shakespeare')
        return autor

    else:
        
        titulo == 'la tuplamorfosis'
        autor = ('Franz Kafka')
        return autor
def calcular_annos_antes_de_morir(titulo):
    
    if titulo == 'papelucho programador':
        annos_antes_muerte = (1985-1983)
        return annos_antes_muerte


    elif titulo == 'don python de la mancha':
        annos_antes_muerte = (1616-1615)
        return annos_antes_muerte
            
    elif titulo == 'raw_input y julieta':
        annos_antes_muerte = (1616-1597)
        return annos_antes_muerte

    else:
        
        titulo == 'la tuplamorfosis'
        annos_antes_muerte = (1924-1915)
        return annos_antes_muerte

libros = [
    ['Papelucho programador', 'Marcela Paz', 1983],
    ['Don Python de la Mancha', 'Miguel de Cervantes', 1615],
    ['Raw_input y Julieta', 'William Shakespeare', 1597],
    ['La tuplamorfosis', 'Franz Kafka', 1915]
    # ...
]

datos_autores = {
    # autor: nacimiento, defuncion, idioma
    'William Shakespeare': [[1564,  4, 26], [1616,  5,  3], 'inglés'],
    'Franz Kafka':         [[1883,  7,  3], [1924,  6,  3], 'alemán'],
    'Marcela Paz':         [[1902,  2, 28], [1985,  6, 12], 'español'],
    'Miguel de Cervantes': [[1547,  9, 29], [1616,  4, 22], ' español']
    # ...
}

titulo = verificar_titulo('Ingrese titulo del libro: ')
print('El libro fue escrito en', obtener_idioma(titulo))
print('por', obtener_autor(titulo))
print('El autor fallecio', calcular_annos_antes_de_morir(titulo), 'años')
print('después de haber escrito el libro')
