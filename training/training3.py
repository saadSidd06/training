"""
Part Three of Lab 7.
Send dragons off on quests based on their stats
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
        roster.update({text[n][0]: [text[n][1], float(text[n][2]), text[n][3].strip()]})    # Strip here because trailing spaces may be left off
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

def add_dragon(roster):
    '''
    Adds a dragon to the roster dictionary
    No return value
    '''
    dragon_name = input("Enter a dragon name: ")
    if dragon_name in roster:
        return (f"{dragon_name} already exists")
    else:
        dragon_type = input("Enter the dragon type: ")
        dragon_stamina = input("Enter the stamina of the dragon: ")
        dragon_training = input("Enter the training level of the dragon: ")
        roster.update({dragon_name: [dragon_type, float(dragon_stamina), dragon_training]})
        return (f"{dragon_name} has been added.")

def remove_dragon(roster):
    """
    Removes a dragon from the roster dictionary
    No return value
    """
    dragon_name = input("Enter a dragon name: ")
    if dragon_name not in roster:
        return (f"{dragon_name} does not exist")
    else:
        roster.pop(dragon_name)
        return (f"{dragon_name} has been removed.")

def revitalize_dragon(roster):
    '''
    Adjust the stamina of the dragon in the roster dictionary
    No return value
    '''
    dragon_name = input("Enter a dragon name: ")
    if dragon_name not in roster:
        return (f"{dragon_name} does not exist")
    else:
        percent = float(input("Enter a percentage: "))
        roster[dragon_name][1] = round((roster[dragon_name][1] + ((percent * roster[dragon_name][1])/100)), 1)
        return (f"{dragon_name}'s stamina is now {roster[dragon_name][1]}")

def do_missions(roster):
    """
    Define missions, determine if a dragon can complete a mission, and adjust stats for the after the mission
    No return values
    """
    missions = {
        'Patrol': (23.4, 'Beginner'),
        'Hunt': (55.1, 'Intermediate'),
        'Chase': (78.4, 'Expert')
    }
    print(f"MISSIONS - Patrol:23.4 Beginner - Hunt:55.1 Intermediate - Chase:78.4 Expert")
    chosen_mission = input("Enter the name of a mission: ")
    if chosen_mission not in missions:
        print(f"Mission {chosen_mission} does not exist")
    else:
        qualified = []
        for n in roster:
            # Check if the dragon qualifies for the mission
            if roster[n][1] >= missions[chosen_mission][0] and roster[n][2] == missions[chosen_mission][1]:
                qualified.append(n)
        if qualified:
            print("Qualifying dragons: " + ", ".join(qualified)) # join puts all the elements of the list together to form a string
        else:
            print(f"Mission {chosen_mission} is impossible!")

def main():
    filename = input("Enter a filename: ")
    roster = read_dragons(filename)
    choice = '1'
    while choice != "6":
        print("")
        print("MENU")
        print("1. Display dragons")
        print("2. Add dragon")
        print("3. Remove dragon")
        print("4. Revitalize dragon")
        print("5. Send on mission")
        print("6. Exit")
        choice = input("Enter choice: ")
        if choice == "1":
            display_dragons(roster)
        elif choice == "2":
            print(add_dragon(roster))
        elif choice == "3":
            print(remove_dragon(roster))
        elif choice == "4":
            print(revitalize_dragon(roster))
        elif choice == "5":
            do_missions(roster)
        elif choice == "6":
            print("Goodbye dragons!")
        else:
            print("Enter a valid choice!")
        
main()