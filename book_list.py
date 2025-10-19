"""
Authors: Arlo Virta, Erik Granse
Date: 2025-10-19
Description: Gets book price information from the user and displays it in a nice format
"""

print('This program summarizes a book list.')  # print intro


def main():  											# call functions and save results under key variable names.
    try:  												# generic exception handling - turn off during development
        num_books, price_list, title_list = inputs()
        total, average = processing(price_list)
        outputs(num_books, price_list, title_list, total, average)
        restart = input('Need more books? Enter y or n: ')  # restart feature
        if restart == 'y':
            print('OK, let\'s create a new list.')
            main()
        else:
            print('Thanks for using the program.')
    except Exception as err:
        print(err)


def inputs():  											# collect info needed from the user.
    print('Enter the number of books that you need ')	# user sets the list length/ repetitions of the for loop
    num_books = get_pos_int()  							# call validation function to collect int > 0
    price_list = []  									# create list to save prices
    title_list = []  									# create list to save titles
    for index in range(num_books):  					# for loop runs user-specified number of times & collects info on each book
        print(f'Enter the cost of book #{index +1}, to the nearest dollar: ')
        book_cost = get_pos_int()  						# call validation function to collect int > 0
        book_title = input('Enter the book title: ')      
        price_list.append(book_cost)  					# build price list
        title_list.append(book_title)                    # add matching book title pair
    return num_books, price_list, title_list


def get_pos_int():  									# collect and validate an int > 0
    pos_int = input('Please enter a whole number: ')
    while pos_int.isnumeric() is False or int(pos_int) == 0:
        pos_int = input('Enter a number greater than 0: ')
    pos_int = int(pos_int)
    return pos_int


def processing(price_list):  							# use the list to calculate summary data
    total = sum(price_list) 							# add up all of the prices
    price_list_len = len(price_list) 					# this is how many prices we have
    average = total / price_list_len 					# calculate the total
    average_rounded = round(average, 2) 				# round the total

    return total, average_rounded


def outputs(num_books, price_list, title_list, total, average):  	# display information about each book, and summary info
    print(f'Info on {num_books} Books Needed')
    print(f'{"Book Title":<20}{"Price":>10}')

    DETAIL_LINE = '{:<12}\t\t${:>8.2f}'
    for index in range(len(price_list)):
        print(DETAIL_LINE.format(title_list[index], price_list[index]))

    print(f'{"Total":<10} ${total:>8.2f}')
    print(f'{"Average":<10} ${average:>8.2f}')


main()  												# call main to start or restart program.