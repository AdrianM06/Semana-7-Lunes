class AnuncioComercial:
    def __init__(self, nombre, cedula, seccion, titulo, cuerpo):
        self.nombre = nombre
        self.cedula = cedula
        self.seccion = seccion
        self.titulo = titulo
        self.cuerpo = cuerpo

class AnuncioClasificado:
    def __init__(self, precio, fecha, cantidad, tipo):
        self.precio = precio
        self.fecha_publicacion = fecha
        self.cantidad_dias = cantidad
        self.tipo_articulo = tipo

class AnuncioClasificadoVehiculo(AnuncioClasificado):
    def __init__(self, precio, fecha, cantidad, tipo, marca, modelo, año, color, km):
        super().__init__(precio, fecha, cantidad, tipo, "Vehiculo")
        self.marca = marca
        self.modelo = modelo
        self.año = año
        self.color = color
        self.km = km

class AnuncioClasificadoVivienda(AnuncioClasificado):
    def __init__(self, precio, fecha, cantidad, tipo, m2, cuartos, baños, puestos, acepta):
        super().__init__(precio, fecha, cantidad, tipo, "Vivienda")
        self.m2 = m2
        self.cuartos = cuartos
        self.baños = baños
        self.puesto_estacionamiento = puestos
        self.acepta_politica =acepta

