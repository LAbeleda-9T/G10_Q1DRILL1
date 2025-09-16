from pyscript import display, document  

def calculate_area(e):
    base1 = float(document.getElementById("base1").value)
    base2 = float(document.getElementById("base2").value)
    height = float(document.getElementById("height").value)

    area = ((base1 + base2) * height) / 2 #formula for area of trapezoid
    display(f'The area of the trapezoid is {area}', target='output') #displaying the result in the output div
