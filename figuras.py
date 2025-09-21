

def rectangulo(base, altura):
	area = base * altura
	perimetro = 2 * (base + altura)
	return area, perimetro

def triangulo(base, altura):
	area = (base * altura) / 2
	hipotenusa = (base ** 2 + altura ** 2) ** 0.5
	perimetro = base + altura + hipotenusa
	return area, perimetro

def circulo(radio):
	area = 3.1416 * (radio**2)
	perimetro = 3.1416 * (2 * radio)
	return area, perimetro
