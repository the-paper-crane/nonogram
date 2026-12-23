
# libraries
# _ set labels
from logic.hints import convert_to_labels

#
def is_solved(set_convert: list[int], solution: list[int]):
    '''
    '''
    return convert_to_labels(set_convert) == convert_to_labels(solution)


