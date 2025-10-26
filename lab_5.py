#import the required libraries
from machine import Pin, I2C
import time

#set the locations and stated of the components we will use on the expansion board
i2c = I2C(1, sda=Pin(14), scl=Pin(15))
sw5 = Pin(22, Pin.IN, Pin.PULL_DOWN) 
led4 = Pin(18, Pin.OUT)

#set the button press count to 0
button_press = 0

#give player the instructions for the game
print("""
welcome to the game, lets test how well you can count
to start you will press the button, then cout to 15 in your head
once you think you have counted 15, press the button to check the actual time that has passed
good luck!
""")

while True:
    #time buffer to debouce the button
    time.sleep(0.2)

    #if statement to check if the button has been pressed and how many times it has been pressed
    #if it can be divided by 2 with no remainders then it is even, if not, it is odd
    if sw5.value() == 1 and button_press%2 == 0:
        #add one to the button pressed count to keep track of how many time the button has been pressed
        button_press = button_press + 1
        #turn the LED on for indication that the timer has started
        led4.value(1)
        #get the initial time
        buffer1 = i2c.readfrom_mem(0x68, 0x00, 1)

        #convert buffer to secconds to make it readable for the players 
        #this also allows you to conver it to an int which we will do later
        for d in buffer1:
            #set the function as global so you can use it later ouside of the for and if statement
            global first_time
            first_time = "{:02x}".format(d)
            #print more instructions to tell the player that the timer has started
            print("start counting")
    elif sw5.value() == 1 and button_press%2 != 0:
        #add one to the button pressed count to keep track of how many time the button has been pressed
        button_press = button_press + 1
        #turn the LED off for indication that the timer has stopped
        led4.value(0)
        #get the initial time
        buffer2 = i2c.readfrom_mem(0x68, 0x00, 1)

        #convert buffer to secconds
        for d in buffer2:
            #set the function as global so you can use it later ouside of the for and if statement
            global second_time
            second_time = "{:02x}".format(d)
            #print more instructions to tell the player that the timer has stopped
            print("timer stopped")
        
        #change the types of the first and last time values to int
        first_time_in = int(first_time)
        second_time_in = int(second_time)
        #subtract the second time from the first to get the difference
        final_time = second_time_in - first_time_in

        #tell the player the result
        if final_time == 15:
            print("you got it!")
        else:
            print("not quite, try again")
        print("your time was", final_time)