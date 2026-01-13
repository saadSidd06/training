"""
Part One of Lab 7.
Store dragon information and create menu for browsing
Author: Saad Siddiqui
When: November 27, 2025
"""

def read_dragons(filename):
    '''
    Extract text from the chosen file, and push the information into the roster dictionary
    Returns roster, which is a dictionary
    '''
    with open(filename, 'r') as file:
        text = file.read()
        text = text.split('\n')

    roster = {}
    for n in range(len(text)):
        # Before we can add to roster, we need to convert text[n], which is a string, into a list
        text[n] = text[n].split(',')
        roster.update({text[n][0]: [text[n][1], float(text[n][2]), text[n][3]]})
    return roster
    
def display_dragons(roster):
    """
    Print out elements of roster, using padding and other formatting
    No return value
    """
    # From the sample format, there are at minimum 17 characters before TYPE appears
    for key in roster.keys():
        dragon_type = roster[key][0]
        dragon_stamina = roster[key][1]
        dragon_training = roster[key][2]
        print(key.ljust(17), "TYPE:", dragon_type, "- STA:", dragon_stamina, "- LVL:", dragon_training)


def main():
    filename = input("Enter a filename: ")
    roster = read_dragons(filename)
    choice = '1'
    while choice != "2":
        print("")
        print("MENU")
        print("1. Display dragons")
        print("2. Exit")
        choice = input("Enter choice: ")
        if choice == "1":
            display_dragons(roster)
        if choice != "1" and choice != "2":
            print("Enter a valid choice!")
    print("Goodbye dragons!")
        
main()