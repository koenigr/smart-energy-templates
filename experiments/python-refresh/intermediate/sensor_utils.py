def calculate_average(measurements):
    return sum(measurements) / len(measurements)


def count_above(measurements, threshold):
    return sum([1 for item in measurements if item > threshold])