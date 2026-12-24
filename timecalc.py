def minCalculator():
    """
    This function will calculate total time with minutes and 
    seconds and return the total time in minutes and seconds.
    """

    flag = True

    totalMinutes = 0
    totalSeconds = 0
    totalHours = 0

    while flag:

        minutes = input("Enter the number of minutes: ")
        seconds = input("Enter the number of seconds: ")

        intMinutes, intSeconds = totalTimeFunction(minutes, seconds)

        totalMinutes += intMinutes
        totalSeconds += intSeconds

        if totalSeconds >= 60:
            totalMinutes += totalSeconds // 60
            totalSeconds = totalSeconds % 60

        if totalMinutes >= 60:
            totalHours = totalMinutes // 60
            totalMinutes = totalMinutes % 60
            
        if totalHours > 0:
            print(f"Total time: {totalHours} hours, {totalMinutes} minutes and {totalSeconds} seconds")
        else:
            print(f"Total time: {totalMinutes} minutes and {totalSeconds} seconds")

        userInput = input("Do you want to enter another time? (y/n): ")
        if userInput.lower() != 'y':
            flag = False

def totalTimeFunction(minutes, seconds):
    """
    This function takes minutes and seconds as input and returns the total time in minutes and seconds.
    """

    intMinutes = int(minutes)
    intSeconds = int(seconds)

    if intSeconds >= 60:
        intMinutes += intSeconds // 60
        intSeconds = intSeconds % 60
    return intMinutes, intSeconds

def main():

    minCalculator()  # Example usage: 5 minutes and 120 seconds

if __name__ == "__main__":
    main()