class RomanConverter:
    def __init__(self):
        # Mapping of Roman numerals to integer values
        self.roman_map = [
            (1000, 'M'), (900, 'CM'), (500, 'D'), (400, 'CD'),
            (100, 'C'), (90, 'XC'), (50, 'L'), (40, 'XL'),
            (10, 'X'), (9, 'IX'), (5, 'V'), (4, 'IV'), (1, 'I')
        ]

    def int_to_roman(self, number):
        if not (0 < number < 4000):
            raise ValueError("Number must be between 1 and 3999")
        
        result = ""
        for value, numeral in self.roman_map:
            while number >= value:
                result += numeral
                number -= value
        return result

# Example usage
converter = RomanConverter()
print(converter.int_to_roman(1987))  # Output: MCMLXXXVII