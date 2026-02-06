from random import normalvariate
import matplotlib.pyplot as plt
from tkinter import *
import tkinter.simpledialog as simpledialog
import tkinter.messagebox as messagebox
import numpy as np

# default starting values so that things can be tested without input each time
age = 35
ret_age = 65
ret_age_adjust = 0
early_ret_age = 0
final_age = 95
years_to_calc = final_age - age
roth_rate = 6.5
ira_rate = 6.5
taxable_rate = 4
retirement_rate = 4.5
roth_start = 0
ira_start = 0
taxable_start = 0
roth_stop_age = 45
roth_contrib = 12000
ira_contrib = 34000
taxable_contrib = 10000
tax_rate_current = 25
tax_rate_ret = 25
inf_rate = 2.2
calc_age = []
ira_calc = []
roth_calc = []
taxable_calc = []
roth_contrib_list = []
rmd_list = []
rmd = 0
yearly_expenses = []
total_nest_egg = []
ira_accumulate = ira_start
roth_accumulate = roth_start
taxable_accumulate = taxable_start
rmd_factor = [27.4, 26.5, 25.6, 24.7, 23.8, 22.9, 22.0, 21.2, 20.3, 19.5, 18.7, 17.9, 17.1, 16.3, 15.5, 14.8, 14.1,
              13.4, 12.7, 12.0, 11.4, \
              10.8, 10.2, 9.6, 9.1, 8.6, 8.1, 7.6, 7.1, 6.7, 6.3, 5.9, 5.5, 5.2, 4.9, 4.5, 4.2, 3.9, 3.7, 3.4, 3.1, 2.9,
              2.6, 2.4, 2.1, \
              1.9, 1.9, 1.9, 1.9, 1.9, 1.9, 1.9, 1.9, 1.9, 1.9, 1.9, 1.9, 1.9, 1.9, 1.9, 1.9, 1.9, 1.9, 1.9, 1.9, 1.9,
              1.9, 1.9, 1.9, \
              1.9, 1.9, 1.9, 1.9, 1.9, 1.9, 1.9, 1.9, 1.9, 1.9, 1.9, 1.9, 1.9, 1.9, 1.9, 1.9, 1.9, 1.9, 1.9, 1.9, 1.9,
              1.9, 1.9, 1.9]
agecalc = age
while agecalc <= final_age:
    calc_age.append(agecalc)
    agecalc = agecalc + 1




agecalc = age


ira_montecarlo = []
ira_mc_value = ira_start
roth_montecarlo = []
roth_mc_value = roth_start
taxable_montecarlo = []
taxable_mc_value = taxable_start
ret_age_total = []
trials = 1000
count = 0
mc_age = []

# expenses and expense catagories
lump = False
total_expenses = 0

rent = 2000
power = 150
water = 75
gas = 100
food = 480
household = 325
car_maint = 140
gasoline = 80
insurance = 300
medical = 300
phone = 150
clothing = 100
entertainment = 125
gifts = 50
tithe = 200
discretionary = 200
vacation = 75
gym = 50
lawn = 50
internet = 50
cable = 50
technology = 20
summed_expenses = technology + cable + internet + lawn + gym + vacation + discretionary + tithe + gifts + entertainment + clothing \
                  + phone + medical + insurance + gasoline + car_maint + household + food + gas + water + power + rent

categories = {age: 'What is your current age?', \
              ret_age: 'What age do you plan to be when you retire?', \
              final_age: 'What age should calculations run through?', \
              roth_rate: 'What is the expected average rate of return for tax free accounts (roth)?', \
              ira_rate: 'What is the expected average rate of return for tax deferred accounts (ira/401k)?', \
              taxable_rate: 'What is the expected average rate of return for taxable accounts?', \
              roth_start: 'What is the current balance for tax free accounts (roth)? ', \
              ira_start: 'What is the current balance for tax deferred accounts (ira/401k)? ', \
              taxable_start: 'What is the current balance for taxable accounts? ', \
              roth_contrib: 'How much per year do you plan to contribute in total to all roth accounts?', \
              ira_contrib: 'How much per year do you plan to contribute in total to all ira/401k accounts? ', \
              taxable_contrib: 'How much per year do you plan to contribute in total to all taxable accounts? ', \
              tax_rate_current: 'What is your current tax rate? ', \
              tax_rate_ret: 'What is your expected retirement tax rate?', \
              inf_rate: 'What is your expected rate of inflation?'}

# make list of ages for calculations
def makeagecalc(agecalc, final_age):
    calc_age.clear()
    while agecalc <= final_age:
        calc_age.append(agecalc)
        agecalc = agecalc + 1
    return calc_age


def get_age():
    global age, ret_age, final_age, agecalc, years_to_calc, calc_age
    age = simpledialog.askinteger('age', 'What is your current age? Current value: ' + str(age)) or age
    ret_age = simpledialog.askinteger('ret_age', 'What age do you plan to be when you retire? Current value: ' + str(
        ret_age)) or ret_age
    final_age = simpledialog.askinteger('final_age', 'What age should calculations run through? Current value: ' + str(
        final_age)) or final_age
    if age > final_age:
        messagebox.showinfo('Error', 'Please enter an age that is less than the final age.')
        get_age()
    else:
        pass
    agecalculation()
    return age, ret_age, final_age, years_to_calc, calc_age


def agecalculation():
    global agecalc, calc_age, years_to_calc
    calc_age = []
    calc_age.clear()
    agecalc = age
    while agecalc <= final_age:
        calc_age.append(agecalc)
        agecalc = agecalc + 1
    agecalc = age
    years_to_calc = final_age - age
    print(calc_age)
    return calc_age, years_to_calc


def inv_return():
    global roth_rate, ira_rate, taxable_rate, retirement_rate, tax_rate_ret, inf_rate  # , tax_rate_current
    roth_rate = simpledialog.askfloat('roth_rate', \
                                      'What is the expected average rate of return for tax free accounts (roth)? Current value: ' + str(
                                          roth_rate)) or roth_rate
    ira_rate = simpledialog.askfloat('ira_rate', \
                                     'What is the expected average rate of return for tax deferred accounts (ira/401k)? Current value: ' + str(
                                         ira_rate)) or ira_rate
    taxable_rate = simpledialog.askfloat('taxable_rate', \
                                         'What is the expected average rate of return for taxable accounts? Current value: ' + str(
                                             taxable_rate)) or taxable_rate
    retirement_rate = simpledialog.askfloat('retirement_rate', \
                                            'What is the expected average rate of return during retirement? Current value: ' + str(
                                                retirement_rate)) or retirement_rate
    tax_rate_ret = simpledialog.askfloat('retirement_tax_rate', \
                                         'What is the expected tax rate during retirement? Current value: ' + str(
                                             tax_rate_ret)) or tax_rate_ret
    inf_rate = simpledialog.askfloat('inf_rate', \
                                     'What is the expected rate of inflation? Current value: ' + str(
                                         inf_rate)) or inf_rate
    # tax_rate_current = simpledialog.askfloat('current_tax_rate', \
    # 'What is the current tax rate? Current value: ' + str(tax_rate_current)) or tax_rate_current
    return roth_rate, ira_rate, taxable_rate, retirement_rate, tax_rate_ret, inf_rate  # , tax_rate_current


def currentbal():
    global roth_start, ira_start, taxable_start, roth_contrib, ira_contrib, taxable_contrib, roth_stop_age
    roth_start = simpledialog.askfloat('roth_start', \
                                       'What is the current balance for tax free accounts (roth)? Current value: ' + str(
                                           roth_start)) or roth_start
    ira_start = simpledialog.askfloat('ira_start', \
                                      'What is the current balance for tax deferred accounts (ira/401k)? Current value: ' + str(
                                          ira_start)) or ira_start
    taxable_start = simpledialog.askfloat('taxable_start', \
                                          'What is the current balance for taxable accounts? Current value: ' + str(
                                              taxable_start)) or taxable_start
    roth_contrib = simpledialog.askfloat('roth_contrib', \
                                         'How much per year do you plan to contribute in total to all roth accounts? Current value: ' + str(
                                             roth_contrib)) or roth_contrib
    ira_contrib = simpledialog.askfloat('ira_contrib', \
                                        'How much per year do you plan to contribute in total to all IRA/401k accounts? Current value: ' + str(
                                            ira_contrib)) or ira_contrib
    taxable_contrib = simpledialog.askfloat('taxable_contrib', \
                                            'How much per year do you plan to contribute in total to all taxable accounts? Current value: ' + str(
                                                taxable_contrib)) or taxable_contrib
    roth_stop_age = simpledialog.askfloat('roth_stop_age', \
                                          'What age will you stop contributing to roth accounts? Current value: ' + str(
                                              roth_stop_age)) or roth_stop_age
    return roth_start, ira_start, taxable_start, roth_contrib, ira_contrib, taxable_contrib, roth_stop_age


def get_expenses():
    global total_expenses, rent, power, water, gas, food, household, car_maint, gasoline, insurance, medical, phone, clothing, \
        entertainment, gifts, tithe, discretionary, vacation, gym, lawn, internet, cable, technology, lump
    MsgBox = messagebox.askquestion('Individual or summed expenses', 'Would you like to input expenses individually?',
                                    icon='warning')
    if MsgBox == 'yes':
        lump = False
        rent = simpledialog.askfloat('rent', 'Please enter monthly rent/mortgage. Current value: ' + str(rent)) or rent
        power = simpledialog.askfloat('power',
                                      'Please enter average monthly power bill. Current value: ' + str(power)) or power
        water = simpledialog.askfloat('water',
                                      'Please enter average monthly water bill. Current value: ' + str(water)) or water
        gas = simpledialog.askfloat('gas', 'Please enter monthly natural gas bill. Current value: ' + str(gas)) or gas
        food = simpledialog.askfloat('food',
                                     'Please enter average monthly food budget. Current value: ' + str(food)) or food
        household = simpledialog.askfloat('household',
                                          'Please enter average monthly household budget. Current value: ' + str(
                                              household)) or household
        car_maint = simpledialog.askfloat('car_maint',
                                          'Please enter monthly car maintainence budget. Current value: ' + str(
                                              car_maint)) or car_maint
        gasoline = simpledialog.askfloat('gasoline', 'Please enter average gasoline budget. Current value: ' + str(
            gasoline)) or gasoline
        insurance = simpledialog.askfloat('insurance',
                                          'Please enter average monthly insurance premiums (car, house, health, other). Current value: ' + str(
                                              insurance)) or insurance
        medical = simpledialog.askfloat('medical', 'Please enter monthly medical budget. Current value: ' + str(
            medical)) or medical
        phone = simpledialog.askfloat('phone',
                                      'Please enter average monthly phone bill. Current value: ' + str(phone)) or phone
        clothing = simpledialog.askfloat('clothing',
                                         'Please enter average monthly clothing budget. Current value: ' + str(
                                             clothing)) or clothing
        entertainment = simpledialog.askfloat('entertainment',
                                              'Please enter average monthly entertainment budget. Current value: ' + str(
                                                  entertainment)) or entertainment
        gifts = simpledialog.askfloat('gifts',
                                      'Please enter average monthly gift budget. Current value: ' + str(gifts)) or gifts
        tithe = simpledialog.askfloat('tithe', 'Please enter monthly tithe and charity budget. Current value: ' + str(
            tithe)) or tithe
        discretionary = simpledialog.askfloat('discretionary',
                                              'Please enter average discretionary budget. Current value: ' + str(
                                                  discretionary)) or discretionary
        vacation = simpledialog.askfloat('vacation', 'Please enter monthly vacation budget. Current value: ' + str(
            vacation)) or vacation
        gym = simpledialog.askfloat('gym', 'Please enter monthly gym budget. Current value: ' + str(gym)) or gym
        lawn = simpledialog.askfloat('lawn', 'Please enter average monthly lawn care budget. Current value: ' + str(
            lawn)) or lawn
        internet = simpledialog.askfloat('internet',
                                         'Please enter average monthly internet bill. Current value: ' + str(
                                             internet)) or internet
        cable = simpledialog.askfloat('cable',
                                      'Please enter average monthly cable bill. Current value: ' + str(cable)) or cable
        technology = simpledialog.askfloat('technology',
                                           'Please enter average technology replacement savings. Current value: ' + str(
                                               technology)) or technology
    else:
        lump = True
        total_expenses = simpledialog.askfloat('total_expenses', \
                                               'Please enter total monthly expenses. Current value: ' + str(
                                                   total_expenses)) or total_expenses
    calc_expenses()
    return yearly_expenses, total_expenses


def calc_expenses():
    global total_expenses, lump, final_age, age, summed_expenses, yearly_expenses
    agecalc = age
    yearly_expenses = []
    if lump == True:
        those_expenses = total_expenses * 12
        while agecalc <= final_age:
            those_expenses = round(those_expenses * (1 + (inf_rate / 100)), 2)
            yearly_expenses.append(those_expenses)
            agecalc = agecalc + 1
    else:
        summed_expenses = (
                                      technology + cable + internet + lawn + gym + vacation + discretionary + tithe + gifts + entertainment + clothing \
                                      + phone + medical + insurance + gasoline + car_maint + household + food + gas + water + power + rent) * 12
        while agecalc <= final_age:
            summed_expenses = round(summed_expenses * (1 + (inf_rate / 100)), 2)
            yearly_expenses.append(summed_expenses)
            agecalc = agecalc + 1
    return yearly_expenses


def roth_contributions():
    global roth_contrib_list
    roth_contrib_list = []
    i = 0
    while calc_age[i] < final_age:
        if calc_age[i] < roth_stop_age:
            roth_contrib_list.append(roth_contrib)
            i = i + 1
        else:
            roth_contrib_list.append(0)
            i = i + 1
    if roth_stop_age < final_age and roth_stop_age > age:
        roth_contrib_list.append(0)
    else:
        roth_contrib_list.append(roth_contrib)
    return roth_contrib_list


def rmd_generate(accumulate, x):  # calculate RMD
    rmd_list.append(round(accumulate / rmd_factor[x], 2))  # calculate RMD, make a list of RMDs
    rmd = (round(accumulate / rmd_factor[x], 2))
    return rmd, rmd_list


def accumulate_generic(start, rate, contrib, output_list, expenses, rmd, agi, tax_rate, i):
    if i == 0:
        output_list.append(start)
    accumulate = output_list[i]
    accumulate = round(max((accumulate - expenses - rmd - (agi * (tax_rate / 100))) * (1 + (rate / 100)) + contrib, 0),
                       2)
    output_list.append(accumulate)
    return accumulate, output_list


def nest_egg_calc(list1, list2, list3, ret_age_in_list, true_false):
    global total_nest_egg, ret_age, ret_age_adjust, early_ret_age
    agecalculation()
    total_nest_egg = []
    i = 0
    while i <= len(list1) - 1:
        total_nest_egg.append(list1[i] + list2[i] + list3[i])
        if i == 0:
            pass
        elif total_nest_egg[i] == 0:
            print(
                'You had ' + str(round(total_nest_egg[ret_age_in_list], 2)) + ' at the start of retirement (age ' + str(
                    ret_age) + ')')
            if list2[0] == 0 and list3[0] == 0 and list1[
                0] > 0:  # final_age - ret_age + 1 should be length of a full lis*t
                print('You ran out of money at age ' + str(final_age - (final_age - ret_age + 1 - len(total_nest_egg))))
            else:
                print('You ran out of money at age ' + str(calc_age[i]))
            early_ret_age = ret_age
            ret_age = ret_age + ret_age_adjust
            break
        elif i == len(list1) - 1:
            count = len(total_nest_egg) - 1
            print(
                'You had ' + str(round(total_nest_egg[ret_age_in_list], 2)) + ' at the start of retirement (age ' + str(
                    ret_age) + ')')
            print(
                'Your nest egg is ' + str(total_nest_egg[count]) + ' at the final calculated age of ' + str(final_age))
            if true_false == True:
                print(str(taxable_calc[i]) + ' is the taxable amount')
                print(str(ira_calc[i]) + ' is the 401k/IRA amount')
                print(str(roth_calc[i]) + ' is the Roth amount')
                ret_age = ret_age - 1
                ret_age_adjust = ret_age_adjust + 1
                retirement_calc_better()
            break
        i = i + 1
    return total_nest_egg, ret_age_adjust, early_ret_age


def retirement_calc_better():
    global ira_calc, roth_calc, taxable_calc
    ira_calc = []
    roth_calc = []
    taxable_calc = []
    i = 0
    calc_expenses()
    agecalculation()
    roth_contributions()
    while calc_age[i] < final_age:
        if calc_age[i] >= 70:
            accumulate = ira_calc[i]
            rmd_generate(accumulate, i)
            if yearly_expenses[i] > rmd + taxable_calc[i] + ira_calc[i]:  # pull from roth
                accumulate_generic(roth_start, retirement_rate, roth_contrib_list[i], roth_calc, \
                                   yearly_expenses[i] - ira_calc[i] - taxable_calc[i], 0, ira_calc[i] + taxable_calc[i],
                                   tax_rate_ret, i)
                ira_calc.append(0)
                taxable_calc.append(0)
                i = i + 1
            elif yearly_expenses[i] > rmd + taxable_calc[i]:  # pull from IRA
                accumulate_generic(ira_start, retirement_rate, 0, ira_calc, \
                                   yearly_expenses[i] - taxable_calc[i], rmd, yearly_expenses[i], tax_rate_ret, i)
                accumulate_generic(roth_start, retirement_rate, roth_contrib_list[i], roth_calc, 0, 0, 0, 0, i)
                taxable_calc.append(0)
                i = i + 1
            elif yearly_expenses[i] > rmd:  # pull from taxable
                accumulate_generic(taxable_start, retirement_rate, 0, taxable_calc, \
                                   yearly_expenses[i] - rmd, 0, yearly_expenses[i], tax_rate_ret, i)
                accumulate_generic(ira_start, retirement_rate, 0, ira_calc, 0, rmd, 0, 0, i)
                accumulate_generic(roth_start, retirement_rate, roth_contrib_list[i], roth_calc, 0, 0, 0, 0, i)
                i = i + 1
            else:  # rmd covers it
                accumulate_generic(taxable_start, retirement_rate, 0, taxable_calc, 0, 0, 0, 0, i)
                accumulate_generic(roth_start, retirement_rate, roth_contrib_list[i], roth_calc, 0, 0, 0, 0, i)
                accumulate_generic(ira_start, retirement_rate, 0, ira_calc, 0, rmd, rmd, tax_rate_ret, i)
                i = i + 1

        elif calc_age[i] >= ret_age:
            if yearly_expenses[i] > taxable_calc[i] + ira_calc[i]:
                accumulate_generic(roth_start, retirement_rate, roth_contrib_list[i], roth_calc, \
                                   yearly_expenses[i] - ira_calc[i] - taxable_calc[i], 0, ira_calc[i] + taxable_calc[i],
                                   tax_rate_ret, i)
                ira_calc.append(0)
                taxable_calc.append(0)
                i = i + 1
            elif yearly_expenses[i] > taxable_calc[i]:
                accumulate_generic(ira_start, retirement_rate, ira_contrib, ira_calc, \
                                   yearly_expenses[i] - taxable_calc[i], 0, yearly_expenses[i], tax_rate_ret, i)
                accumulate_generic(roth_start, retirement_rate, roth_contrib_list[i], roth_calc, 0, 0, 0, 0, i)
                taxable_calc.append(0)
                i = i + 1
            else:
                accumulate_generic(roth_start, retirement_rate, roth_contrib_list[i], roth_calc, 0, 0, 0, 0, i)
                accumulate_generic(ira_start, retirement_rate, 0, ira_calc, 0, 0, 0, 0, i)
                accumulate_generic(taxable_start, retirement_rate, 0, taxable_calc, yearly_expenses[i], 0,
                                   yearly_expenses[i], tax_rate_ret, i)
                i = i + 1

        else:
            accumulate_generic(roth_start, roth_rate, roth_contrib_list[i], roth_calc, 0, 0, 0, 0, i)
            accumulate_generic(ira_start, ira_rate, ira_contrib, ira_calc, 0, 0, 0, 0, i)
            accumulate_generic(taxable_start, taxable_rate, taxable_contrib, taxable_calc, 0, 0, 0, 0, i)
            i = i + 1
    nest_egg_calc(ira_calc, roth_calc, taxable_calc, final_age - ret_age, True)
    return ira_calc, taxable_calc, roth_calc

    # geometric brownian motion
    # deltaS = S(mu*deltaT + sigma*episilon*(deltaT**0.5))
    # S = stock price
    # mu = expected return --> set at rate of inflation 2.2
    # sigma = stdev of return
    # t = time (step size, we can do annulaized returns and leave it alone, or be fancy and do month to month
    # episilon = random factor
    # this means that the new stock price increases by the rate of return then is either further modified (increased or decreased)
    # by the random factor. so for an average return of 6.5, could do 2.2 increase due to inflation and a normal distribution with a mean of 4.3
    # percent


def monte_carlo_generic(start, rate, contrib, output_list):
    global trials, montecarlo, mc_value, mc_age, empty_list
    # output_list = []
    montecarlo = []
    empty_list = []
    mc_age = []
    mc_value = start
    n = ret_age
    for n in range(ret_age, final_age + 1):  # build the empty list
        empty_list.append(0)
    i = 0
    while calc_age[i] <= ret_age:  # build the list of monte carlo values
        mc_value = round(mc_value * (1 + (inf_rate + normalvariate(rate - inf_rate, 15)) / 100),
                         2)  # using a normal with mean of ira rate and std dev equal to ira rate.  I've heard 15% is a reasonable stdev
        montecarlo.append(mc_value)
        mc_value = mc_value + contrib
        mc_age.append(age + i)
        i = i + 1
        # plt.plot(mc_age, taxable_montecarlo)
    # plt.show()
    for item in montecarlo:
        output_list.append(item)
    return mc_age, montecarlo, mc_value, output_list, empty_list


def mc_percentile_calc(p25, p50, p75, age, ret_age, retirement_rate, yearly_expenses, empty_list):
    global p25list, p50list, p75list
    p25list = []
    p50list = []
    p75list = []
    z = ret_age - age  # 30
    i = 0
    while z < years_to_calc:  # 60
        accumulate_generic(p25, retirement_rate, 0, p25list, yearly_expenses[z], 0, yearly_expenses[z], tax_rate_ret, i)
        accumulate_generic(p50, retirement_rate, 0, p50list, yearly_expenses[z], 0, yearly_expenses[z], tax_rate_ret, i)
        accumulate_generic(p75, retirement_rate, 0, p75list, yearly_expenses[z], 0, yearly_expenses[z], tax_rate_ret, i)
        z = z + 1
        i = i + 1
    print('In the 25th percentile case:')
    nest_egg_calc(p25list, empty_list, empty_list, 0, False)
    print('In the 50th percentile case:')
    nest_egg_calc(p50list, empty_list, empty_list, 0, False)
    print('In the 75th percentile case:')
    nest_egg_calc(p75list, empty_list, empty_list, 0, False)


def run_mc():
    global count, trials, mc_age, ira_montecarlo, trials, x, ret_age_total, roth_montecarlo, taxable_montecarlo, p25, p50, p75, empty_list
    trials = simpledialog.askinteger('trials', 'Please enter total number of monte carlo trials. Current value: ' + str(
        trials)) or trials
    x = 0
    calc_expenses()
    p25 = 0
    p50 = 0
    p75 = 0
    plt.clf()
    ret_age_total = []
    print(str(trials) + ' is the trials')
    while x < trials:
        roth_montecarlo = []
        ira_montecarlo = []
        taxable_montecarlo = []
        monte_carlo_generic(roth_start, roth_rate, roth_contrib, roth_montecarlo)
        monte_carlo_generic(ira_start, ira_rate, ira_contrib, ira_montecarlo)
        monte_carlo_generic(taxable_start, taxable_rate, taxable_contrib, taxable_montecarlo)
        x = x + 1
        ret_age_total.append((ira_montecarlo[len(ira_montecarlo) - 1] + roth_montecarlo[len(roth_montecarlo) - 1] +
                              taxable_montecarlo[len(taxable_montecarlo) - 1]))
        plt.plot(mc_age,
                 [ira_montecarlo[z] + roth_montecarlo[z] + taxable_montecarlo[z] for z in range(len(ira_montecarlo))])
    a = np.array(ret_age_total)
    p25 = np.percentile(a, 25)
    p50 = np.percentile(a, 50)  # return 50th percentile, e.g median.
    p75 = np.percentile(a, 75)
    print('The 25th percentile of your total retirement nest egg at ' + str(ret_age) + ' is: ' + str(round((p25), 2)))
    print('The 50th percentile of your total retirement nest egg at ' + str(ret_age) + ' is: ' + str(round((p50), 2)))
    print('The 75th percentile of your total retirement nest egg at ' + str(ret_age) + ' is: ' + str(round((p75), 2)))

    mc_percentile_calc(p25, p50, p75, age, ret_age, retirement_rate, yearly_expenses, empty_list)

    plt.xlabel('Age')
    plt.ylabel('Account value')
    plt.show()
    return p25, p50, p75, empty_list


def close():
    exit()



# makes the drop down boxes like file in the window

window = Tk()
window.title("Retirement Calculations")
menubar = Menu(window)

filemenu = Menu(menubar, tearoff=0)
filemenu.add_command(label='Close', command=close)
menubar.add_cascade(label='File', menu=filemenu)
window.config(menu=menubar)

# makes a button in the window
label1 = Label(window, text='Input information')
label1.pack()
button1 = Button(window, text="Age information", command=get_age)
button1.pack()
button2 = Button(window, text="Assumed rates of return", command=inv_return)
button2.pack()
button3 = Button(window, text="Accounts and planned contributions", command=currentbal)
button3.pack()

label2 = Label(window, text='Expenses')
label2.pack()
button5 = Button(window, text='Input expenses', command=get_expenses)
button5.pack()

label3 = Label(window, text='Run calculations')
label3.pack()
button6 = Button(window, text='Do all the retirement calculations', command=retirement_calc_better)
button6.pack()
button7 = Button(window, text='Monte Carlo simulations', command=run_mc)
button7.pack()

plt.xlabel('Age')
plt.ylabel('Account value')
plt.show()

window.mainloop()

# here are the current things to add:
#   1) incorporate taxes as an added expense --> I think this is done
#   2) put a cutoff where roth contributions gets swapped to non-roth contributions (taxable) --> I think this is done
#   3) tax optimizer, try to minimize tax burden or medicare costs using roth withdraws
#   4) boomer mode - how much to die with nothing
#   5) medicare optimizer
#   6) when can I retire?  Can you retire early
#   7) optimize things  --> better functions, code much shorter now
