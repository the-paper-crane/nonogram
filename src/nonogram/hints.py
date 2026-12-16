
# a function to take a Set in bitmap form to convert into labels
def convert_to_labels(set_data: list) -> list:
    '''
    '''
    scale = len(set_data[0])
    contents = []
    for r in range(scale):
        row = []
        count = 0
        for c in range(scale):
            count += set_data[r][c]
            if (set_data[r][c] != 1 or c == scale - 1) and count > 0:
                row.append(count)
                count = 0
        contents.append(row)
    return contents

# a function to enable vertical stacking in a label
def format_labels(n_list: list, separator: str) -> str:
    '''
    '''
    # convert the list integers to strings
    s_list = [str(n) for n in n_list]
    # output a formatted string using variable separator
    return separator.join(s_list)