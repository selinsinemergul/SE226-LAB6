import geometry_utils as gu

functions = {
    "circle_area": gu.circle_area,
    "circle_perimeter": gu.circle_perimeter,
    "rectangle_area": gu.rectangle_area,
    "rectangle_perimeter": gu.rectangle_perimeter,
    "triangle_area": gu.triangle_area
}

print("Available shapes: circle, rectangle, triangle")
print("Available calculations: _area, _perimeter (e.g., circle_area)")

operation = input("Enter the operation you want to perform: ")

try:
    if operation.startswith("circle"):
        r = float(input("Enter radius: "))
        result = functions[operation](r)

    elif operation.startswith("rectangle"):
        w = float(input("Enter width: "))
        h = float(input("Enter height: "))
        result = functions[operation](w, h)

    elif operation.startswith("triangle"):
        b = float(input("Enter base: "))
        h = float(input("Enter height: "))
        result = functions[operation](b, h)

    else:
        raise KeyError

    print("Result:", round(result, 2))

except ValueError as e:
    print("Input Error:", e)
except KeyError:
    print("Invalid operation.")