import os
import time
def start():
    clear()
    word = input()
    if word == "*544#":
        mainmenu()
    else:
        print("Wrong")
def clear():
    os.system('cls' if os.name == 'nt' else 'clear')
def mainmenu():
    clear()
    print(f"______MAIN MENU_____")
    print(f"0:  Sh5=240MB 1hr")
    print(f"1.  Buy Data Bundles")
    print(f"2.  OFA YA MTAA")
    print(f"3.  Okolewa")
    print(f"4.  Daily")
    print(f"5.  Weekly")
    print(f"6.  Monthly")
    print(f"7.  MakeUrBundle")
    print(f"8.  Okoa")
    print(f"9.  No Expiry")
    print(f"10. Fun Zone")
    print(f"11. Lipa Mdogo")
    print(f"12. Data+")
    print(f"13. GIFT")
    print(f"98. MORE")
    try:
        input_main_menu = int(input())
        if input_main_menu == 0:
            Sh5_240MB_1hr()
        elif input_main_menu == 1:
            Buy_Data_Bundles()
        elif input_main_menu == 2:
            OFA_YA_MTAA()
        elif input_main_menu == 3:
            Okolewa()
        elif input_main_menu == 4:
            Daily()
        elif input_main_menu == 5:
            Data_Plus()
        elif input_main_menu == 6:
            Lipa_Mdogo_Mdogo()
        elif input_main_menu == 7:
            Skiza_Tunes()
        elif input_main_menu == 8:
            print(f"Invalid Input! ")
        elif input_main_menu == 9:
            print(f"Invalid Input! ")
        elif input_main_menu == 10:
            print(f"Invalid Input! ")
        elif input_main_menu == 11:
            print(f"Invalid Input! ")
        elif input_main_menu == 12:
            Skiza_Tunes()
        elif input_main_menu == 13:
            Skiza_Tunes()
        elif input_main_menu == 98:
            Skiza_Tunes()
        else:
            clear()
            print(f"Invalid Input! Try Again ")
            time.sleep(2)
            mainmenu()
    except ValueError:
        print(f"Invalid Input! ")
        time.sleep(2)
        mainmenu()

def Sh5_240MB_1hr():
    clear()
    print()
    print("Pay with MPESA")
    price=5
    print(f"Total MPESA amount = {price}")
    print("1. Proceed")
    print("2. Decline")
    print()
    print("0: BACK      00: HOME")
    try:
        DECISION = int(input())
        if DECISION == 1:
            proceed()
        elif DECISION == 2:
            print(decline())
        elif DECISION == 0 or DECISION == 00:
            mainmenu()
        else:
            clear()
            print(f"Invalid Input! Try Again ")
            time.sleep(2)
            Sh5_240MB_1hr()
    except ValueError:
        print("Invalid Input!")
        time.sleep(2)
        Sh5_240MB_1hr()

def proceed():
    clear()
    print("You have paid with M-Pesa. Thank You")

def decline():
    clear()
    return f"Thank you for choosing SAFARICOM"

#1. DATADEALS
def Buy_Data_Bundles():
    clear()
    print("1.  Daily+Hourly")
    print("2.  Weekly+Monthly")
    print("3.  OFA YA MTAA")
    print("4.  Sh 20 = 1GB 1Hr")
    print("5.  Make Ur Bundle")
    print("6.  TUNUKIWA")
    print("7.  Sherehe Bundles")
    print("8.  GIFTaFRIEND")
    print("9.  Nyakua Bonus ")
    print("10. Dabo Kredo(NEW)")
    try:
        choice = int(input())
        if choice == 1:
            Daily_Hourly() 
        elif choice == 2:
            Weekly_Monthly()
        elif choice == 3:
            OFA_YA_MTAA()
        elif choice == 4:
            sh_20_1GB()
        elif choice == 5:
            Make_Ur_Bundle()
        elif choice == 6:
            TUNUKIWA()
        elif choice == 7:
            Sherehe_Bundles()
        elif choice == 8:
            GIFTaFRIEND()
        elif choice == 9:
            Nyakua_Bonus()
        elif choice == 10:
            Dabo_Kredo_NEW()
        else:
            clear()
            print("Invalid Input!")
            time.sleep(3)
            Buy_Data_Bundles()

    except ValueError:
        print("Invalid Input!")
        time.sleep(3)
        Buy_Data_Bundles()
#1. DATADEALS,1.  Daily+Hourly
def Daily_Hourly():
    clear()
    print("1:Sh 15=500MB 1Hr")
    print("2:Sh 20=1GB 1Hr")
    print("3:Sh 25=1.5GB 1Hr")
    print("4:Sh 50=1.5GB 3Hr")
    print("5:Sh 75=775MB 24Hr")
    print("6:Sh 99=1GB 24Hr")
    print("7:Sh 100=2GB till midnight")
    print("8:Sh 250=5GB 3Days")
    print("9:Sh 200=600MB Daily for 3Days")
    try:
        choice = int(input())
        if choice == 1:
            sh_15_500MB()
        elif choice == 2:
            sh_20_1GB()
        elif choice == 3:
            sh_25_1_5GB()
        elif choice == 4:
            sh_50_1_5GB()
        elif choice == 5:
            sh_75_775MB()
        elif choice == 6:
            sh_99_1GB()
        elif choice == 7:
            sh_100_2GB()
        elif choice == 8:
            sh_250_5GB()
        elif choice == 9:
            sh_200_600MB()
        else:
            clear()
            print("Invalid Input!")
            time.sleep(2)
            Daily_Hourly()

    except ValueError:
        print("Invalid Input!")
        time.sleep(2)
        Daily_Hourly()

#1. DATADEALS,1.Daily+Hourly,1:Sh 15=500MB 1Hr
def sh_15_500MB():
    clear()
    print("Confirm purchase of Sh 15=500MB 1hr")
    print("Pay with:")
    print("1. Airtime")
    print("2. M-Pesa")
    print("3. Pay with Okoa")
    try:
        choice = int(input())
        if choice == 1:
            clear()
            print("You have paid with Airtime. Thank You")
            time.sleep(2)
            clear()
            return
        elif choice == 2:
            clear()
            print("You have paid with M-Pesa. Thank You")
            time.sleep(2)
            clear()
            return
        
        elif choice == 3:
            clear()
            print("You have paid with Okoa. Thank You")
            time.sleep(2)
            clear()
            return
        else:
            clear()
            print("Invalid Input!")
            time.sleep(3)
            sh_15_500MB()
            
        
    except ValueError:
        clear()
        print("Invalid Input!")
        time.sleep(3)
        sh_15_500MB()

#1. DATADEALS,1.  Daily+Hourly,2:Sh 20=1GB 1Hr
def sh_20_1GB():
    clear()
    print("Confirm purchase of Sh 20=1GB 1hr")
    print("Pay with:")
    print("1. Airtime")
    print("2. M-Pesa")
    print("3. Pay with Okoa")
    try:
        choice = int(input())
        if choice == 1:
            clear()
            print("You have paid with Airtime. Thank You")
            time.sleep(2)
            clear()
            return
        elif choice == 2:
            clear()
            print("💀💀💀💀💀You have nothing here bro")
            time.sleep(2)
            clear()
            return
        elif choice == 3:
            clear()
            print("You have paid with Okoa. Thank You")
            time.sleep(2)
            clear()
            return
        else:
            clear()
            print("Invalid Input!")
            print("Please Try Again")
            time.sleep(2)
            sh_20_1GB()
    except ValueError:
        clear()
        print("Invalid Input!")
        print("Please Try Again")
        time.sleep(2)
        sh_20_1GB()

#1. DATADEALS,1.  Daily+Hourly,3:Sh 25=1.5GB 1Hr
def sh_25_1_5GB():
    clear()
    print("Confirm purchase of Sh 25=1.5 GB 1hr")
    print("Pay with:")
    print("1. Airtime")
    print("2. M-Pesa")
    print("3. Pay with Okoa")
    try:
        choice = int(input())
        if choice == 1:
            clear()
            print("You have paid with Airtime. Thank You")
            time.sleep(2)
            clear()
            return
        elif choice == 2:
            clear()
            print("You have paid with M-Pesa. Thank You")
            time.sleep(2)
            clear()
            return
        
        elif choice == 3:
            clear()
            print("You have paid with Okoa. Thank You")
            time.sleep(2)
            clear()
            return
        else:
            clear()
            print("Invalid Input!")
            time.sleep(3)
            sh_25_1_5GB()

    except ValueError:
        clear()
        print("Invalid Input!")
        time.sleep(3)
        sh_25_1_5GB()

#1. DATADEALS,1.  Daily+Hourly,4:Sh 50=1.5GB 3Hr
def sh_50_1_5GB():
    clear()
    print("Confirm purchase of Sh 50=1.5 GB 3hr")
    print("Pay with:")
    print("1. Airtime")
    print("2. M-Pesa")
    print("3. Pay with Okoa")
    try:
        choice = int(input())
        if choice == 1:
            clear()
            print("You have paid with Airtime. Thank You")
            time.sleep(2)
            clear()
            return
        elif choice == 2:
            clear()
            print("You have paid with M-Pesa. Thank You")
            time.sleep(2)
            clear()
            return
        
        elif choice == 3:
            clear()
            print("You have paid with Okoa. Thank You")
            time.sleep(2)
            clear()
            return
        else:
            clear()
            print("Invalid Input!")
            time.sleep(3)
            sh_50_1_5GB()
    except ValueError:
        clear()
        print("Invalid Input!")
        time.sleep(3)
        sh_50_1_5GB()

#1. DATADEALS,1.  Daily+Hourly,5:Sh 75=775MB 24Hr
def sh_75_775MB():
    clear()
    print("Confirm purchase of Sh 75=775 MB 1hr")
    print("Pay with:")
    print("1. Airtime")
    print("2. M-Pesa")
    print("3. Pay with Okoa")
    try:
        choice = int(input())
        if choice == 1:
            clear()
            print("You have paid with Airtime. Thank You")
            time.sleep(2)
            clear()
            return
        elif choice == 2:
            clear()
            print("You have paid with M-Pesa. Thank You")
            time.sleep(2)
            clear()
            return
        
        elif choice == 3:
            clear()
            print("You have paid with Okoa. Thank You")
            time.sleep(2)
            clear()
            
        else:
            clear()
            print("Invalid Input!")
            time.sleep(3)
            sh_75_775MB()


    except ValueError:
        clear()
        print("Invalid Input!")
        time.sleep(3)
        sh_75_775MB()

#1. DATADEALS,1.  Daily+Hourly,6:Sh 99=1GB 24Hr
def sh_99_1GB():
    clear()
    print("Confirm purchase of Sh 99=1 GB 24hr")
    print("Pay with:")
    print("1. Airtime")
    print("2. M-Pesa")
    print("3. Pay with Okoa")
    try:
        choice = int(input())
        if choice == 1:
            clear()
            print("You have paid with Airtime. Thank You")
            time.sleep(2)
            clear()
            return
        elif choice == 2:
            clear()
            print("You have paid with M-Pesa. Thank You")
            time.sleep(2)
            clear()
            return
        
        elif choice == 3:
            clear()
            print("You have paid with Okoa. Thank You")
            time.sleep(2)
            clear()
            return
        else:
            clear()
            print("Invalid Input!")
            time.sleep(3)
            sh_99_1GB()

    except ValueError:
        clear()
        print("Invalid Input!")
        time.sleep(3)
        sh_99_1GB()

#1. DATADEALS,1.  Daily+Hourly,7:Sh 100=2GB till midnight
def sh_100_2GB():
    clear()
    print("Confirm purchase of Sh 100=2GB till midnight")
    print("Pay with:")
    print("1. Airtime")
    print("2. M-Pesa")
    print("3. Pay with Okoa")
    try:
        choice = int(input())
        if choice == 1:
            clear()
            print("You have paid with Airtime. Thank You")
            time.sleep(2)
            clear()
            return
        elif choice == 2:
            clear()
            print("You have paid with M-Pesa. Thank You")
            time.sleep(2)
            clear()
            return
        
        elif choice == 3:
            clear()
            print("You have paid with Okoa. Thank You")
            time.sleep(2)
            clear()
            return
        else:
            clear()
            print("Invalid Input!")
            time.sleep(2)
            sh_100_2GB()
    except ValueError:
        clear()
        print("Invalid Input!")
        time.sleep(2)
        sh_100_2GB()

#1. DATADEALS,1.  Daily+Hourly,8:Sh 250=5GB 3Days
def sh_250_5GB():
    clear()
    print("Confirm purchase of Sh 250=5GB 3Days")
    print("Pay with:")
    print("1. Airtime")
    print("2. M-Pesa")
    print("3. Pay with Okoa")
    try:
        choice = int(input())
        if choice == 1:
            clear()
            print("You have paid with Airtime. Thank You")
            time.sleep(2)
            clear()
            return
        elif choice == 2:
            clear()
            print("You have paid with M-Pesa. Thank You")
            time.sleep(2)
            clear()
            return
        
        elif choice == 3:
            clear()
            print("You have paid with Okoa. Thank You")
            time.sleep(2)
            clear()
            return
        else:
            clear()
            print("Invalid Input!")
            time.sleep(3)
            sh_250_5GB()
    except ValueError:
        clear()
        print("Invalid Input!")
        time.sleep(3)
        sh_250_5GB()

#1. DATADEALS,1.  Daily+Hourly,9:Sh 200=600MB Daily for 3Days
def sh_200_600MB():
    clear()
    print("Confirm purchase of Sh 200=600MB Daily for 3Days")
    print("Pay with:")
    print("1. Airtime")
    print("2. M-Pesa")
    print("3. Pay with Okoa")
    try:
        choice = int(input())
        if choice == 1:
            clear()
            print("You have paid with Airtime. Thank You")
            time.sleep(2)
            clear()
            return
        elif choice == 2:
            clear()
            print("You have paid with M-Pesa. Thank You")
            time.sleep(2)
            clear()
            return
        
        elif choice == 3:
            clear()
            print("You have paid with Okoa. Thank You")
            time.sleep(2)
            clear()
            return
        else:
            clear()
            print("Invalid Input!")
            time.sleep(3)
            sh_200_600MB()

    except ValueError:
        clear()
        print("Invalid Input!")
        time.sleep(3)
        sh_200_600MB()

#1. DATADEALS,2.  Weekly+Monthly
def Weekly_Monthly():
    clear()
    print("1:Sh 300=5GB 7Days")
    print("2:Sh 250=2GB 30Days")
    print("3:Sh 500=5GB 30Days")
    print("4:Sh 250=150MB Daily for 30Days")
    try:
        choice = int(input())
        if choice == 1:
            sh_300_5GB()
        elif choice == 2:
            sh_250_2GB()
        elif choice == 3:
            sh_500_5GB()
        elif choice == 4:
            sh_250_150MB()
        else:
            clear()
            print("Invalid Input!")
            time.sleep(2)
            Weekly_Monthly()

    except ValueError:
        print("Invalid Input!")
        time.sleep(2)
        Weekly_Monthly()

#1. DATADEALS,2.  Weekly+Monthly,1:Sh 300=5GB 7Days
def sh_300_5GB():
    clear()
    print("Confirm purchase of Sh 300=5GB 7Days")
    print("Pay with:")
    print("1. Airtime")
    print("2. M-Pesa")
    print("3. Pay with Okoa")
    try:
        choice = int(input())
        if choice == 1:
            clear()
            print("You have paid with Airtime. Thank You")
            time.sleep(2)
            clear()
            return
        elif choice == 2:
            clear()
            print("You have paid with M-Pesa. Thank You")
            time.sleep(2)
            clear()
            return
        
        elif choice == 3:
            clear()
            print("You have paid with Okoa. Thank You")
            time.sleep(2)
            clear()
            return
        else:
            clear()
            print("Invalid Input!")
            time.sleep(3)
            sh_300_5GB()

    except ValueError:
        clear()
        print("Invalid Input!")
        time.sleep(3)
        sh_300_5GB()

#1. DATADEALS,2.  Weekly+Monthly,2:Sh 250=2GB 30Days
def sh_250_2GB():
    clear()
    print("Confirm purchase of Sh 250=2GB 30Days")
    print("Pay with:")
    print("1. Airtime")
    print("2. M-Pesa")
    print("3. Pay with Okoa")
    try:
        choice = int(input())
        if choice == 1:
            clear()
            print("You have paid with Airtime. Thank You")
            time.sleep(2)
            clear()
            return
        elif choice == 2:
            clear()
            print("You have paid with M-Pesa. Thank You")
            time.sleep(2)
            clear()
            return
        
        elif choice == 3:
            clear()
            print("You have paid with Okoa. Thank You")
            time.sleep(2)
            clear()
            return
        else:
            clear()
            print("Invalid Input!")
            time.sleep(3)
            sh_250_2GB()


    except ValueError:
        clear()
        print("Invalid Input!")
        time.sleep(3)
        sh_250_2GB()

#1. DATADEALS,2.  Weekly+Monthly,3:Sh 500=5GB 30Days
def sh_500_5GB():
    clear()
    print("Confirm purchase of Sh 500=5GB 30Days")
    print("Pay with:")
    print("1. Airtime")
    print("2. M-Pesa")
    print("3. Pay with Okoa")
    try:
        choice = int(input())
        if choice == 1:
            clear()
            print("You have paid with Airtime. Thank You")
            time.sleep(2)
            clear()
            return
        elif choice == 2:
            clear()
            print("You have paid with M-Pesa. Thank You")
            time.sleep(2)
            clear()
            return
        
        elif choice == 3:
            clear()
            print("You have paid with Okoa. Thank You")
            time.sleep(2)
            clear()
            return
        else:
            clear()
            print("Invalid Input!")
            time.sleep(3)
            sh_500_5GB()


    except ValueError:
        clear()
        print("Invalid Input!")
        time.sleep(3)
        sh_500_5GB()

#1. DATADEALS,2.  Weekly+Monthly,4:Sh 250=150MB Daily for 30Days
def sh_250_150MB():
    clear()
    print("Confirm purchase of Sh 250=150MB Daily for 30Days")
    print("Pay with:")
    print("1. Airtime")
    print("2. M-Pesa")
    print("3. Pay with Okoa")
    try:
        choice = int(input())
        if choice == 1:
            clear()
            print("You have paid with Airtime. Thank You")
            time.sleep(2)
            clear()
            return
        elif choice == 2:
            clear()
            print("You have paid with M-Pesa. Thank You")
            time.sleep(2)
            clear()
            return
        
        elif choice == 3:
            clear()
            print("You have paid with Okoa. Thank You")
            time.sleep(2)
            clear()
            return
        else:
            clear()
            print("Invalid Input!")
            time.sleep(3)
            sh_250_150MB()


    except ValueError:
        clear()
        print("Invalid Input!")
        time.sleep(3)
        sh_250_150MB()

#1. DATADEALS,3. OFA YA MTAA
def OFA_YA_MTAA():
    clear()
    print("1:Sh 125=1.75GB 24hr")
    print("2:Sh 25=1.5GB 1hr")
    print("3:Sh 30=2GB 3hr")
    print("4:Sh 99=1GB 24hr")
    try:
        choice = int(input())
        if choice == 1:
            sh_125_1_75GB()
        elif choice == 2:
            sh_25_1_5GB()
        elif choice == 3:
            sh_30_2GB()
        elif choice == 4:
            sh_99_1GB()
        else:
            clear()
            print("Invalid Input!")
            time.sleep(2)
            OFA_YA_MTAA()

    except ValueError:
        print("Invalid Input!")
        time.sleep(2)
        OFA_YA_MTAA()

#1. DATADEALS,3. OFA YA MTAA,1:Sh 125=1.75GB 24hr
def sh_125_1_75GB():
    clear()
    print("Confirm purchase of Sh 125=1.75GB 24hr")
    print("Pay with:")
    print("1. Airtime")
    print("2. M-Pesa")
    print("3. Pay with Okoa")
    try:
        choice = int(input())
        if choice == 1:
            clear()
            print("You have paid with Airtime. Thank You")
            time.sleep(2)
            clear()
            return
        elif choice == 2:
            clear()
            print("You have paid with M-Pesa. Thank You")
            time.sleep(2)
            clear()
            return
        
        elif choice == 3:
            clear()
            print("You have paid with Okoa. Thank You")
            time.sleep(2)
            clear()
            return
        else:
            clear()
            print("Invalid Input!")
            time.sleep(3)
            sh_125_1_75GB()

    except ValueError:
        clear()
        print("Invalid Input!")
        time.sleep(3)
        sh_125_1_75GB()

#1. DATADEALS,3. OFA YA MTAA,3:Sh 30=2GB 3hr
def sh_30_2GB():
    clear()
    print("Confirm purchase of 3:Sh 30=2GB 3hr")
    print("Pay with:")
    print("1. Airtime")
    print("2. M-Pesa")
    print("3. Pay with Okoa")
    try:
        choice = int(input())
        if choice == 1:
            clear()
            print("You have paid with Airtime. Thank You")
            time.sleep(2)
            clear()
            return
        elif choice == 2:
            clear()
            print("You have paid with M-Pesa. Thank You")
            time.sleep(2)
            clear()
            return
        
        elif choice == 3:
            clear()
            print("You have paid with Okoa. Thank You")
            time.sleep(2)
            clear()
            return
        else:
            clear()
            print("Invalid Input!")
            time.sleep(3)
            sh_30_2GB()

    except ValueError:
        clear()
        print("Invalid Input!")
        time.sleep(3)
        sh_30_2GB()

#1. DATADEALS,5.  Make Ur Bundle
def Make_Ur_Bundle():
    clear()
    print("What is your preferred Validity")
    print("1:1 Hour")
    print("2:3 Hours")
    print("3:Midnight")
    print("4:24 Hours")
    print("5:3 Days")
    print("6:7 Days")
    print("7:15 Days")
    print("8:30 Days")
    print("9:Popular Offers")
    print("0:BACK")
    try:
        choice = int(input())
        match choice:
            case 1:
                clear()
                hr_1()
            case 2:
                clear()
                hr_3()
            case 3:
                clear()
                midnight()
            case 4:
                clear()
                hr_24()
            case 5:
                clear()
                day_3()
            case 6:
                clear()
                day_7()
            case 7:
                clear()
                day_15()
            case 8:
                clear()
                day_30()
            case 9:
                clear()
                popular_offers()
            case 0:
                clear()
                Buy_Data_Bundles()
            case _:
                clear()
                print("Invalid Input")
                time.sleep(2)
                Make_Ur_Bundle()
    except ValueError:
        clear()
        print("Invalid Input!")
        time.sleep(3)
        Make_Ur_Bundle()

#1. DATADEALS,5.  Make Ur Bundle,1:1 Hour
def hr_1():
    clear()
    print("You have successfully bought bundles for 1 hour")
    time.sleep(2)
    clear()

#1. DATADEALS,5.  Make Ur Bundle,2:3 Hours
def hr_3():
    clear()
    print("You have successfully bought bundles for 3 hours")
    time.sleep(2)
    clear()

#1. DATADEALS,5.  Make Ur Bundle,3:Midnight
def midnight():
    clear()
    print("You have successfully bought bundles till midnight")
    time.sleep(2)
    clear()

#1. DATADEALS,5.  Make Ur Bundle,4:24 Hours
def hr_24():
    clear()
    print("You have successfully bought bundles for 24 Hours")
    time.sleep(2)
    clear()

#1. DATADEALS,5.  Make Ur Bundle,5:3 Days
def day_3():
    clear()
    print("You have successfully bought bundles for 3 Days")
    time.sleep(2)
    clear()

#1. DATADEALS,5.  Make Ur Bundle,6:7 Days
def day_7():
    clear()
    print("You have successfully bought bundles for 7 Days")
    time.sleep(2)
    clear()

#1. DATADEALS,5.  Make Ur Bundle,7:15 Days
def day_15():
    clear()
    print("You have successfully bought bundles for 15 Days")
    time.sleep(2)
    clear()

#1. DATADEALS,5.  Make Ur Bundle,8:30 Days
def day_30():
    clear()
    print("You have successfully bought bundles for 30 Days")
    time.sleep(2)
    clear()

#1. DATADEALS,5.  Make Ur Bundle,9:Popular Offers
def popular_offers():
    clear()
    print("1: SH15=500MB 1HR")
    print("2: SH20=400MB 3HR")
    print("3: SH50=500MB MID_NIGHT")
    print("4: SH20=185MB MID_NIGHT")
    print("5: SH20=150MB 24HR")
    print("6: SH75=775MB 24HR")
    print("7: SH100=650MB 3DAY")
    print("0:BACK")
    choice = int(input())
    try:
        match choice:
            case 1:
                clear()
                hr1_500()
            case 2:
                clear()
                hr3_400()
            case 3:
                clear()
                mid_night_500()
            case 4:
                clear()
                mid_night_185()
            case 5:
                clear()
                hr24_150()
            case 6:
                clear()
                hr24_775()
            case 7:
                clear()
                day3_650()
            case 0:
                clear()
                Make_Ur_Bundle()
            case _:
                clear()
                print("Invalid Input!")
                time.sleep(2)
                popular_offers()
    except ValueError:
        clear()
        print("Invalid Input!")
        time.sleep(2)
        popular_offers()

#1. DATADEALS,5.  Make Ur Bundle,9:Popular Offers,1: SH15=500MB 1HR
def hr1_500():
    clear()
    print("Confirm purchase of SH15=500MB 1HR")
    print("Pay with:")
    print("1. Airtime")
    print("2. M-Pesa")
    print("3. Pay with Okoa")
    try:
        choice = int(input())
        if choice == 1:
            clear()
            print("You have paid with Airtime. Thank You")
            time.sleep(2)
            clear()
            return
        elif choice == 2:
            clear()
            print("You have paid with M-Pesa. Thank You")
            time.sleep(2)
            clear()
            return
        
        elif choice == 3:
            clear()
            print("You have paid with Okoa. Thank You")
            time.sleep(2)
            clear()
            return
        else:
            clear()
            print("Invalid Input!")
            time.sleep(3)
            hr1_500()

    except ValueError:
        clear()
        print("Invalid Input!")
        time.sleep(3)
        hr1_500()

#1. DATADEALS,5.  Make Ur Bundle,9:Popular Offers,2: SH20=400MB 3HR
def hr3_400():
        clear()
        print("Confirm purchase of SH20=400MB 3HR")
        print("Pay with:")
        print("1. Airtime")
        print("2. M-Pesa")
        print("3. Pay with Okoa")
        try:
            choice = int(input())
            if choice == 1:
                clear()
                print("You have paid with Airtime. Thank You")
                time.sleep(2)
                clear()
                return
            elif choice == 2:
                clear()
                print("You have paid with M-Pesa. Thank You")
                time.sleep(2)
                clear()
                return
            
            elif choice == 3:
                clear()
                print("You have paid with Okoa. Thank You")
                time.sleep(2)
                clear()
                return
            else:
                clear()
                print("Invalid Input!")
                time.sleep(3)
                hr3_400()

        except ValueError:
            clear()
            print("Invalid Input!")
            time.sleep(3)
            hr3_400()

#1. DATADEALS,5.  Make Ur Bundle,9:Popular Offers,3: SH50=500MB MID_NIGHT
def mid_night_500():
    clear()
    print("Confirm purchase of SH50=500MB MID_NIGHT")
    print("Pay with:")
    print("1. Airtime")
    print("2. M-Pesa")
    print("3. Pay with Okoa")
    try:
        choice = int(input())
        if choice == 1:
            clear()
            print("You have paid with Airtime. Thank You")
            time.sleep(2)
            clear()
            return
        elif choice == 2:
            clear()
            print("You have paid with M-Pesa. Thank You")
            time.sleep(2)
            clear()
            return
        
        elif choice == 3:
            clear()
            print("You have paid with Okoa. Thank You")
            time.sleep(2)
            clear()
            return
        else:
            clear()
            print("Invalid Input!")
            time.sleep(3)
            mid_night_500()

    except ValueError:
        clear()
        print("Invalid Input!")
        time.sleep(3)
        mid_night_500()

#1. DATADEALS,5.  Make Ur Bundle,9:Popular Offers,4: SH20=185MB MID_NIGHT
def mid_night_185():
    clear()
    print("Confirm purchase of SH20=185MB MID_NIGHT")
    print("Pay with:")
    print("1. Airtime")
    print("2. M-Pesa")
    print("3. Pay with Okoa")
    try:
        choice = int(input())
        if choice == 1:
            clear()
            print("You have paid with Airtime. Thank You")
            time.sleep(2)
            clear()
            return
        elif choice == 2:
            clear()
            print("You have paid with M-Pesa. Thank You")
            time.sleep(2)
            clear()
            return
        
        elif choice == 3:
            clear()
            print("You have paid with Okoa. Thank You")
            time.sleep(2)
            clear()
            return
        else:
            clear()
            print("Invalid Input!")
            time.sleep(3)
            mid_night_185()

    except ValueError:
        clear()
        print("Invalid Input!")
        time.sleep(3)
        mid_night_185()

#1. DATADEALS,5.  Make Ur Bundle,9:Popular Offers,5: SH20=150MB 24HR
def hr24_150():
    clear()
    print("Confirm purchase of SH20=150MB 24HR")
    print("Pay with:")
    print("1. Airtime")
    print("2. M-Pesa")
    print("3. Pay with Okoa")
    try:
        choice = int(input())
        if choice == 1:
            clear()
            print("You have paid with Airtime. Thank You")
            time.sleep(2)
            clear()
            return
        elif choice == 2:
            clear()
            print("You have paid with M-Pesa. Thank You")
            time.sleep(2)
            clear()
            return
        
        elif choice == 3:
            clear()
            print("You have paid with Okoa. Thank You")
            time.sleep(2)
            clear()
            return
        else:
            clear()
            print("Invalid Input!")
            time.sleep(3)
            hr24_150()

    except ValueError:
        clear()
        print("Invalid Input!")
        time.sleep(3)
        hr24_150()

#1. DATADEALS,5.  Make Ur Bundle,9:Popular Offers,6: SH75=775MB 24HR
def hr24_775():
    clear()
    print("Confirm purchase of SH75=775MB 24HR")
    print("Pay with:")
    print("1. Airtime")
    print("2. M-Pesa")
    print("3. Pay with Okoa")
    try:
        choice = int(input())
        if choice == 1:
            clear()
            print("You have paid with Airtime. Thank You")
            time.sleep(2)
            clear()
            return
        elif choice == 2:
            clear()
            print("You have paid with M-Pesa. Thank You")
            time.sleep(2)
            clear()
            return
        
        elif choice == 3:
            clear()
            print("You have paid with Okoa. Thank You")
            time.sleep(2)
            clear()
            return
        else:
            clear()
            print("Invalid Input!")
            time.sleep(3)
            hr24_775()

    except ValueError:
        clear()
        print("Invalid Input!")
        time.sleep(3)
        hr24_775()

#1. DATADEALS,5.  Make Ur Bundle,9:Popular Offers,7: SH100=650MB 3DAY
def day3_650():
    clear()
    print("Confirm purchase of SH100=650MB 3DAY")
    print("Pay with:")
    print("1. Airtime")
    print("2. M-Pesa")
    print("3. Pay with Okoa")
    try:
        choice = int(input())
        if choice == 1:
            clear()
            print("You have paid with Airtime. Thank You")
            time.sleep(2)
            clear()
            return
        elif choice == 2:
            clear()
            print("You have paid with M-Pesa. Thank You")
            time.sleep(2)
            clear()
            return
        
        elif choice == 3:
            clear()
            print("You have paid with Okoa. Thank You")
            time.sleep(2)
            clear()
            return
        else:
            clear()
            print("Invalid Input!")
            time.sleep(3)
            day3_650()

    except ValueError:
        clear()
        print("Invalid Input!")
        time.sleep(3)
        day3_650()

#1. DATADEALS,6.  TUNUKIWA
def TUNUKIWA():
    clear()
    print("1:Sh50=1.5GB,3hr")
    print("2:Sh99=1GB,24hr")
    print("3:Sh100=2GB,3day")
    print("4:Sh250=2GB,30day")
    print("5:Sh50=5GB,till 6am today")
    print("6:Sh100=2GB,till midnight")
    print("7:Sh3000=65GB,30Days,5G Ready")
    print("8:Sh5000=1000GB,30Days,5G Ready")
    print("98:MORE")
    try:
        choice = int(input())
        match choice:
            case 1:
                clear()
                sh_50_1_5GB()
            case 2:
                clear()
                sh_99_1GB()
            case 3:
                clear()
                sh_100_2GB()
            case 4:
                clear()
                sh_250_2GB()
            case 5:
                clear()
                sh_50_5GB()
            case 6:
                clear()
                sh_100_2GB()
            case 7:
                clear()
                sh_3000_65GB()
            case 8:
                clear()
                sh_5000_1000GB()
            case 98:
                clear()
                _MORE_()
            case _:
                clear()
                print("Invalid Input")
                time.sleep(2)
                TUNUKIWA()
    except ValueError:
        clear()
        print("Invalid Input")
        time.sleep(2)
        TUNUKIWA()
        
#1. DATADEALS,6.  TUNUKIWA,5:Sh50=5GB,till 6am today
def sh_50_5GB():
    clear()
    print("Confirm purchase of Sh50=5GB,till 6am today")
    print("Pay with:")
    print("1. Airtime")
    print("2. M-Pesa")
    print("3. Pay with Okoa")
    try:
        choice = int(input())
        if choice == 1:
            clear()
            print("You have paid with Airtime. Thank You")
            time.sleep(2)
            clear()
            return
        elif choice == 2:
            clear()
            print("You have paid with M-Pesa. Thank You")
            time.sleep(2)
            clear()
            return
        
        elif choice == 3:
            clear()
            print("You have paid with Okoa. Thank You")
            time.sleep(2)
            clear()
            return
        else:
            clear()
            print("Invalid Input!")
            time.sleep(3)
            sh_50_5GB()

    except ValueError:
        clear()
        print("Invalid Input!")
        time.sleep(3)
        sh_50_5GB()
                
#1. DATADEALS,6.  TUNUKIWA,7:Sh3000=65GB,30Days,5G Ready
def sh_3000_65GB():
    clear()
    print("Confirm purchase of Sh3000=65GB,30Days,5G Ready")
    print("Pay with:")
    print("1. Airtime")
    print("2. M-Pesa")
    print("3. Pay with Okoa")
    try:
        choice = int(input())
        if choice == 1:
            clear()
            print("You have paid with Airtime. Thank You")
            time.sleep(2)
            clear()
            return
        elif choice == 2:
            clear()
            print("You have paid with M-Pesa. Thank You")
            time.sleep(2)
            clear()
            return
        
        elif choice == 3:
            clear()
            print("You have paid with Okoa. Thank You")
            time.sleep(2)
            clear()
            return
        else:
            clear()
            print("Invalid Input!")
            time.sleep(3)
            sh_3000_65GB()

    except ValueError:
        clear()
        print("Invalid Input!")
        time.sleep(3)
        sh_3000_65GB()

#1. DATADEALS,6.  TUNUKIWA,8:Sh5000=1000GB,30Days,5G Ready
def sh_5000_1000GB():
    clear()
    print("Confirm purchase of Sh5000=1000GB,30Days,5G Ready")
    print("Pay with:")
    print("1. Airtime")
    print("2. M-Pesa")
    print("3. Pay with Okoa")
    try:
        choice = int(input())
        if choice == 1:
            clear()
            print("You have paid with Airtime. Thank You")
            time.sleep(2)
            clear()
            return
        elif choice == 2:
            clear()
            print("You have paid with M-Pesa. Thank You")
            time.sleep(2)
            clear()
            return
        
        elif choice == 3:
            clear()
            print("You have paid with Okoa. Thank You")
            time.sleep(2)
            clear()
            return
        else:
            clear()
            print("Invalid Input!")
            time.sleep(3)
            sh_5000_1000GB()

    except ValueError:
        clear()
        print("Invalid Input!")
        time.sleep(3)
        sh_5000_1000GB()

#1. DATADEALS,6.  TUNUKIWA,98:MORE,
def _MORE_():
    clear()
    print("9:Sh10000=200GB,30Days,5G Ready")
    print("0:BACK")
    try:
        choice = int(input())
        match choice:
            case 9:
                clear()
                sh10000_200GB()
            case 0:
                clear()
                TUNUKIWA()
            case _:
                clear()
                print("Invalid Input")
                time.sleep(2)
                _MORE_()
    except ValueError:
        clear()
        print("Invalid Input")
        time.sleep(2)
        _MORE_()
        
#1. DATADEALS,6.  TUNUKIWA,98:MORE,9:Sh10000=200GB,30Days,5G Ready
def sh10000_200GB():
    clear()
    print("Confirm purchase of Sh10000=200GB,30Days,5G Ready")
    print("Pay with:")
    print("1. Airtime")
    print("2. M-Pesa")
    print("3. Pay with Okoa")
    try:
        choice = int(input())
        if choice == 1:
            clear()
            print("You have paid with Airtime. Thank You")
            time.sleep(2)
            clear()
            return
        elif choice == 2:
            clear()
            print("You have paid with M-Pesa. Thank You")
            time.sleep(2)
            clear()
            return
        
        elif choice == 3:
            clear()
            print("You have paid with Okoa. Thank You")
            time.sleep(2)
            clear()
            return
        else:
            clear()
            print("Invalid Input!")
            time.sleep(3)
            sh10000_200GB()

    except ValueError:
        clear()
        print("Invalid Input!")
        time.sleep(3)
        sh10000_200GB()

#1. DATADEALS,7. Sherehe Bundles
def Sherehe_Bundles():
    clear()
    print("1: Enter amount to spend(Sh50-Sh10000)")
    print("2: Enter Data in (MBs) that you wish to use daily(10MBs-85000MBs)")
    print("0: BACK")
    try:
        choice = int(input())
        match choice:
            case 1:
                clear()
                amount_spend()
            case 2:
                clear()
                data_mbs()
            case 0:
                clear()
                Buy_Data_Bundles()
            case _:
                clear()
                print("Invalid Input!")
                time.sleep(3)
                Sherehe_Bundles()
    except ValueError:
        clear()
        print("Invalid Input!")
        time.sleep(3)
        Sherehe_Bundles()

#1. DATADEALS,7. Sherehe Bundles,1: Enter amount to spend(Sh50-Sh10000)
def amount_spend():
    clear()
    try:
        amount = int(input("Enter the amount of Shillings you wish to spend (Sh50-Sh10000)\n0:BACK"))
        print()
        if amount == 0:
            clear()
            Sherehe_Bundles()
        elif amount < 50 or amount > 10000:
            clear()
            print("Invalid amount! Please enter between Sh50 and Sh10000.")
            time.sleep(2)
            amount_spend()
        else:
            clear()
            print(f"You have bought bundles worth Sh{amount}. Thank you!")
            time.sleep(2)
            clear()
            return
    except ValueError:
        clear()
        print("Invalid input")
        time.sleep(2)
        amount_spend()

#1. DATADEALS,7. Sherehe Bundles,2: Enter Data in (MBs)that you wish to use daily(10MBs-85000MBs)
def data_mbs():
    clear()
    print("Enter Data in (MBs)that you wish to use daily(10MBs-85000MBs)")
    try:
        mbs = int(input("Enter the amount of MBs you wish to use daily (10MBs-85000MBs)\n0:BACK"))
        print()
        if mbs == 0:
            clear()
            Sherehe_Bundles()
        elif mbs < 10 or mbs > 85000:
            clear()
            print("Invalid amount! Please enter between 10MBs and 85000MBs.")
            time.sleep(2)
            data_mbs()
        else:
            clear()
            print(f"You have set your daily usage to {mbs}MBs. Thank you!")
            time.sleep(2)
            clear()
            return
    except ValueError:
        clear()
        print("Invalid input")
        time.sleep(2)
        data_mbs()

#1. DATADEALS, 8.  GIFTaFRIEND
def GIFTaFRIEND():
    clear()
    print("Gift yourself or a friend")
    print("1:Sh 100=2GB 24hrs")
    print("2:Sh 200=1GB 1hr")
    print("3:Sh 50=1.5GB 3hr")
    print("4:Sh 1000=8GB+400Mins+1000SMS ")
    print("5:Sh 99=300MB+Spotify Mini(NEW) ")
    print("6:SKIZA GIFT Your loved one (NEW)")
    try:
        choice = int(input())
        if choice == 1:
            clear()
            sh_100_2GB()
        elif choice == 2:
            clear()
            sh_200_1GB()
        elif choice == 3:
            clear()
            sh_50_1_5GB()
        elif choice == 4:
            clear()
            sh_1000_8GB()
        elif choice == 5:
            clear()
            sh_99_300MB()
        elif choice == 6:
            clear()
            skiza_gift()
        else:
            clear()
            print("Invalid Input!")
            time.sleep(2)
            GIFTaFRIEND()
    except ValueError:
        clear()
        print("Invalid Input!")
        time.sleep(2)
        GIFTaFRIEND()
#1. DATADEALS, 8.  GIFTaFRIEND,1:Sh 100=2GB 24hrs
def sh_100_2GB():
    clear()
    print("Enter the phone number you wish to gift 2GB for 24hrs")
    phone_number = input("")
    if len(phone_number) != 10 or not phone_number.isdigit():
        clear()
        print("Invalid phone number! Please enter a valid 10-digit number.")
        time.sleep(2)
        sh_100_2GB()
    else:
        clear()
        print(f"You have successfully gifted {phone_number} with 2GB for 24hrs. Thank you!")
        time.sleep(2)
        clear()
        return
    
#1. DATADEALS, 8.  GIFTaFRIEND,2:Sh 200=1GB 1hr
def sh_200_1GB():   
    clear()
    print("Enter the phone number you wish to gift 1GB for 1hr")
    phone_number = input("")
    if len(phone_number) != 10 or not phone_number.isdigit():
        clear()
        print("Invalid phone number! Please enter a valid 10-digit number.")
        time.sleep(2)
        sh_200_1GB()
    else:
        clear()
        print(f"You have successfully gifted {phone_number} with 1GB for 1hr. Thank you!")
        time.sleep(2)
        clear()
        return  
#1. DATADEALS, 8.  GIFTaFRIEND,3:Sh 50=1.5GB 3hr
def sh_50_1_5GB():
    clear()
    print("Enter the phone number you wish to gift 1.5GB for 3hrs")
    phone_number = input("")
    if len(phone_number) != 10 or not phone_number.isdigit():
        clear()
        print("Invalid phone number! Please enter a valid 10-digit number.")
        time.sleep(2)
        sh_50_1_5GB()
    else:
        clear()
        print(f"You have successfully gifted {phone_number} with 1.5GB for 3hrs. Thank you!")
        time.sleep(2)
        clear()
        return
#1. DATADEALS, 8.  GIFTaFRIEND,4:Sh 1000=8GB+400Mins+1000SMS
def sh_1000_8GB():
    clear()
    print("Enter the phone number you wish to gift 8GB, 400 Mins, and 1000 SMS")
    phone_number = input("")
    if len(phone_number) != 10 or not phone_number.isdigit():
        clear()
        print("Invalid phone number! Please enter a valid 10-digit number.")
        time.sleep(2)
        sh_1000_8GB()
    else:
        clear()
        print(f"You have successfully gifted {phone_number} with 8GB, 400 Mins, and 1000 SMS. Thank you!")
        time.sleep(2)
        clear()
        return
#1. DATADEALS, 8.  GIFTaFRIEND,5:Sh 99=300MB+Spotify Mini(NEW)
def sh_99_300MB():
    clear()
    print("Enter the phone number you wish to gift 300MB and Spotify Mini")
    phone_number = input("")
    if len(phone_number) != 10 or not phone_number.isdigit():
        clear()
        print("Invalid phone number! Please enter a valid 10-digit number.")
        time.sleep(2)
        sh_99_300MB()
    else:
        clear()
        print(f"You have successfully gifted {phone_number} with 300MB and Spotify Mini. Thank you!")
        time.sleep(2)
        clear()
        return  

#1. DATADEALS, 8.  GIFTaFRIEND,6:SKIZA GIFT Your loved one (NEW)
def skiza_gift():
    clear()
    print("Select an option:")
    print("1:Kshs 10=7day Skiza gift")
    print("2:Kshs 40=30day Skiza gift")
    print("3:Redeem Skiza tune Gift")
    print("4:About Skiza Gifts")
    print("0:BACK")
    try:
        choice = int(input())
        if choice == 1:
            clear()
            print("You have successfully gifted a 7-day Skiza gift for Kshs 10. Thank you!")
            time.sleep(2)
            clear()
            return
        elif choice == 2:
            clear()
            print("You have successfully gifted a 30-day Skiza gift for Kshs 40. Thank you!")
            time.sleep(2)
            clear()
            return
        elif choice == 3:
            clear()
            print("Redeem your Skiza tune gift here.")
            time.sleep(2)
            clear()
            return
        elif choice == 4:
            clear()
            about_skiza_gifts()
        elif choice == 0:
            clear()
            GIFTaFRIEND()
        else:
            clear()
            print("Invalid Input!")
            time.sleep(2)
            skiza_gift()

    except ValueError:
        clear()
        print("Invalid Input!")
        time.sleep(2)
        skiza_gift()
#1. DATADEALS, 8.  GIFTaFRIEND,6:SKIZA GIFT Your loved one (NEW),4:About Skiza Gifts
def about_skiza_gifts():
    clear()
    print("1:What is Gift your loved one offer?.")
    print("2:How much does it cost?")
    print("3:Is the beneficiary charged?")
    print("4:How does the recipient redeem the gift?")
    print("0:BACK  98:MORE")
    try:
        choice = int(input())
        if choice == 1:
            clear()
            print("Gift your loved one offer allows you to gift Skiza tunes to your loved ones.")
            time.sleep(2)
            clear()
            return
        elif choice == 2:
            clear()
            print("The cost of gifting varies, starting from Kshs 10 for a 7-day gift.")
            time.sleep(2)
            clear()
            return
        elif choice == 3:
            clear()
            print("No, the beneficiary is not charged for receiving the gift.")
            time.sleep(2)
            clear()
            return
        elif choice == 4:
            clear()
            print("The recipient can redeem the gift by following the instructions sent via SMS.")
            time.sleep(2)
            clear()
            return
        elif choice == 0:
            clear()
            skiza_gift()
        elif choice == 98:
            clear()
            _about_MORE_()
        else:
            clear()
            print("Invalid Input!")
            time.sleep(2)
            about_skiza_gifts()

    except ValueError:
        clear()
        print("Invalid Input!")
        time.sleep(2)
        about_skiza_gifts()

#1. DATADEALS, 8.  GIFTaFRIEND,6:SKIZA GIFT Your loved one (NEW),98:MORE
def _about_MORE_():
    clear()
    print("5:What is the validity of the gift?")
    print("6:What is the validity of the tune?")
    print("7:Do the resources roll over?")
    print("8:Will the Skiza tune autorenew?")
    print("0:BACK 98:MORE")
    try:
        choice = int(input())
        if choice == 5:
            clear()
            print("The validity of the gift varies, typically from 7 days to 30 days.")
            time.sleep(2)
            clear()
            return
        elif choice == 6:
            clear()
            print("The validity of the tune is usually 30 days.")
            time.sleep(2)
            clear()
            return
        elif choice == 7:
            clear()
            print("No, the resources do not roll over.")
            time.sleep(2)
            clear()
            return
        elif choice == 8:
            clear()
            print("Yes, the Skiza tune will autorenew unless cancelled.")
            time.sleep(2)
            clear()
            return
        elif choice == 0:
            clear()
            about_skiza_gifts()
        elif choice == 98:
            clear()
            _aboutt_MORE_()
        else:
            clear()
            print("Invalid Input!")
            time.sleep(2)
            _about_MORE_()
    except ValueError:
        clear()
        print("Invalid Input!")
        time.sleep(2)
        _about_MORE_()
#1. DATADEALS, 8.  GIFTaFRIEND,6:SKIZA GIFT Your loved one (NEW),98:MORE,98:MORE
def _aboutt_MORE_():
    clear()
    print("9:Who is eligible to use the service?")
    print("0:BACK")
    try:
        choice = int(input())
        if choice == 9:
            clear()
            print("Any Safaricom subscriber can use the service.")
            time.sleep(2)
            clear()
            return
        elif choice == 0:
            clear()
            _about_MORE_()
        else:
            clear()
            print("Invalid Input!")
            time.sleep(2)
            _aboutt_MORE_()
    except ValueError:
        clear()
        print("Invalid Input!")
        time.sleep(2)
        _aboutt_MORE_()

#1. DATADEALS,9.  Nyakua Bonus
def Nyakua_Bonus():
    clear()
    print("1:Check My Target")
    print("2:Check My daily usage")
    print("3:Check My FREE Data Balance") 
    print("4:Join Data Bonus")
    print("5:Opt Out/Unsubscribe")
    print("6:How it works/FAQs")
    print("0:BACK  98:MORE")
    try:
        choice = int(input())
        if choice == 1:
            clear()
            check_my_target()
        elif choice == 2:
            clear()
            check_my_daily_usage()
        elif choice == 3:
            clear()
            check_my_free_data_balance()
        elif choice == 4:
            clear()
            join_data_bonus()
        elif choice == 5:
            clear()
            opt_out_unsubscribe()   
        elif choice == 6:
            clear()
            how_it_works_faqs()
        elif choice == 0:
            clear()
            Buy_Data_Bundles()
        elif choice == 98:
            clear()
            _nyakua_MORE_()
        else:
            clear()
            print("Invalid Input!")
            time.sleep(2)
            Nyakua_Bonus()
    except ValueError:
        clear()
        print("Invalid Input!")
        time.sleep(2)
        Nyakua_Bonus()
#1. DATADEALS,9.  Nyakua Bonus,1:Check My Target
def check_my_target():
    clear()
    print("Your current target is 100MBs. You have used 50MBs today.")
    time.sleep(2)
    clear()
    return  
#1. DATADEALS,9.  Nyakua Bonus,2:Check My daily usage
def check_my_daily_usage():
    clear()
    print("You have used 50MBs today out of your daily target of 100MBs.")
    time.sleep(2)
    clear()
    return
#1. DATADEALS,9.  Nyakua Bonus,3:Check My FREE Data Balance
def check_my_free_data_balance():
    clear()
    print("You have 200MBs of FREE Data Balance remaining.")
    time.sleep(2)
    clear()
    return
#1. DATADEALS,9.  Nyakua Bonus,4:Join Data Bonus
def join_data_bonus():
    clear()
    print("You have successfully joined the Data Bonus program.")
    print("You will receive bonus data based on your daily usage.")
    time.sleep(2)
    clear()
    return
#1. DATADEALS,9.  Nyakua Bonus,5:Opt Out/Unsubscribe
def opt_out_unsubscribe():
    clear()
    print("You have successfully opted out of the Data Bonus program.")
    print("You will no longer receive bonus data.")
    time.sleep(2)
    clear()
    return  
#1. DATADEALS,9.  Nyakua Bonus,6:How it works/FAQs
def how_it_works_faqs():
    clear()
    print("1:What is Nyakua Bonus?")
    print("2:How do I join Nyakua Bonus?")
    print("3:How do I check my target?")
    print("4:How do I check my daily usage?")
    print("5:How do I check my FREE Data Balance?")
    print("0:BACK  98:MORE")
    try:
        choice = int(input())
        if choice == 1:
            clear()
            print("Nyakua Bonus is a program that rewards you with bonus data based on your daily usage.")
            time.sleep(2)
            clear()
            return
        elif choice == 2:
            clear()
            print("You can join Nyakua Bonus by dialing *544# and following the prompts.")
            time.sleep(2)
            clear()
            return
        elif choice == 3:
            clear()
            check_my_target()
        elif choice == 4:
            clear()
            check_my_daily_usage()
        elif choice == 5:
            clear()
            check_my_free_data_balance()
        elif choice == 0:
            clear()
            Nyakua_Bonus()
        elif choice == 98:
            clear()
            _nyakua_MORE_()
        else:
            clear()
            print("Invalid Input!")
            time.sleep(2)
            how_it_works_faqs()

    except ValueError:
        clear()
        print("Invalid Input!")
        time.sleep(2)
        how_it_works_faqs() 
#1. DATADEALS,9.  Nyakua Bonus,98:MORE
def _nyakua_MORE_():

    clear()
    print("7:What is the validity of the bonus data?")
    print("8:Can I transfer my bonus data?")
    print("9:How do I cancel my subscription?")
    print("0:BACK")
    try:
        choice = int(input())
        if choice == 7:
            clear()
            print("The validity of the bonus data is 30 days.")
            time.sleep(2)
            clear()
            return
        elif choice == 8:
            clear()
            print("No, you cannot transfer your bonus data.")
            time.sleep(2)
            clear()
            return
        elif choice == 9:
            clear()
            print("You can cancel your subscription by dialing *544# and following the prompts.")
            time.sleep(2)
            clear()
            return
        elif choice == 0:
            clear()
            Nyakua_Bonus()
        else:
            clear()
            print("Invalid Input!")
            time.sleep(2)
            _nyakua_MORE_()

    except ValueError:
        clear()
        print("Invalid Input!")
        time.sleep(2)
        _nyakua_MORE_()

#1. DATADEALS,10. Dabo Kredo(NEW)
def Dabo_Kredo_NEW():
    clear()
    print("1:Choose Ur Dabo Kredo")
    print("2:Sh 20=Kredo 40,24hr")
    print("3:Sh 50=Kredo 100 24hrs")
    print("4:Sh 100=Kredo 200 24hrs")
    print("5:Stop Auto Renewal")
    print("0:BACK")
    try:
        choice = int(input())
        if choice == 1:
           clear()
           choose_dabo_kredo()
        elif choice == 2:
            clear()
            dabo_kredo_20()
        elif choice == 3:
            clear()
            dabo_kredo_50()
        elif choice == 4:
            clear()
            dabo_kredo_100()
        elif choice == 5:
            clear()
            stop_auto_renewal()
        elif choice == 0:
            clear()
            Buy_Data_Bundles()
        else:
            clear()
            print("Invalid Input!")
            time.sleep(2)
            Dabo_Kredo_NEW()
    except ValueError:
        clear()
        print("Invalid Input!")
        time.sleep(2)
        Dabo_Kredo_NEW()
#1. DATADEALS,10. Dabo Kredo(NEW),1:Choose Ur Dabo Kredo
def choose_dabo_kredo():
    clear()
    print("Choose your Dabo Kredo:")
    print("1:Sh 20=Kredo 40,24hr")
    print("2:Sh 50=Kredo 100,24hrs")
    print("3:Sh 100=Kredo 200,24hrs")
    print("0:BACK")
    try:
        choice = int(input())
        if choice == 1:
            clear()
            dabo_kredo_20()
        elif choice == 2:
            clear()
            dabo_kredo_50()
        elif choice == 3:
            clear()
            dabo_kredo_100()
        elif choice == 0:
            clear()
            Dabo_Kredo_NEW()
        else:
            clear()
            print("Invalid Input!")
            time.sleep(2)
            choose_dabo_kredo()
    except ValueError:
        clear()
        print("Invalid Input!")
        time.sleep(2)
        choose_dabo_kredo()
#1. DATADEALS,10. Dabo Kredo(NEW),2:Sh 20=Kredo 40,24hr
def dabo_kredo_20():
    clear()
    print("Confirm purchase of Sh 20=Kredo 40,24hr")
    print("Pay with:")
    print("1. Airtime")
    print("2. M-Pesa")
    print("3. Pay with Okoa")
    try:
        choice = int(input())
        if choice == 1:
            clear()
            print("You have paid with Airtime. Thank You")
            time.sleep(2)
            clear()
            return
        elif choice == 2:
            clear()
            print("You have paid with M-Pesa. Thank You")
            time.sleep(2)
            clear()
            return
        
        elif choice == 3:
            clear()
            print("You have paid with Okoa. Thank You")
            time.sleep(2)
            clear()
            return
        else:
            clear()
            print("Invalid Input!")
            time.sleep(3)
            dabo_kredo_20()

    except ValueError:
        clear()
        print("Invalid Input!")
        time.sleep(3)
        dabo_kredo_20()
#1. DATADEALS,10. Dabo Kredo(NEW),3:Sh 50=Kredo 100,24hrs
def dabo_kredo_50():
    clear()
    print("Confirm purchase of Sh 50=Kredo 100,24hrs")
    print("Pay with:")
    print("1. Airtime")
    print("2. M-Pesa")
    print("3. Pay with Okoa")
    try:
        choice = int(input())
        if choice == 1:
            clear()
            print("You have paid with Airtime. Thank You")
            time.sleep(2)
            clear()
            return
        elif choice == 2:
            clear()
            print("You have paid with M-Pesa. Thank You")
            time.sleep(2)
            clear()
            return
        
        elif choice == 3:
            clear()
            print("You have paid with Okoa. Thank You")
            time.sleep(2)
            clear()
            return
        else:
            clear()
            print("Invalid Input!")
            time.sleep(3)
            dabo_kredo_50()

    except ValueError:
        clear()
        print("Invalid Input!")
        time.sleep(3)
        dabo_kredo_50()
#1. DATADEALS,10. Dabo Kredo(NEW),4:Sh 100=Kredo 200,24hrs
def dabo_kredo_100():
    clear()
    print("Confirm purchase of Sh 100=Kredo 200,24hrs")
    print("Pay with:")
    print("1. Airtime")
    print("2. M-Pesa")
    print("3. Pay with Okoa")
    try:
        choice = int(input())
        if choice == 1:
            clear()
            print("You have paid with Airtime. Thank You")
            time.sleep(2)
            clear()
            return
        elif choice == 2:
            clear()
            print("You have paid with M-Pesa. Thank You")
            time.sleep(2)
            clear()
            return
        
        elif choice == 3:
            clear()
            print("You have paid with Okoa. Thank You")
            time.sleep(2)
            clear()
            return
        else:
            clear()
            print("Invalid Input!")
            time.sleep(3)
            dabo_kredo_100()

    except ValueError:
        clear()
        print("Invalid Input!")
        time.sleep(3)
        dabo_kredo_100()
#1. DATADEALS,10. Dabo Kredo(NEW),5:Stop Auto Renewal
def stop_auto_renewal():
    clear()
    print("You have successfully stopped the auto-renewal for your Dabo Kredo.")
    print("You will not be charged for the next renewal.")
    time.sleep(2)
    clear()
    return

#3.  Okolewa  
def Okolewa():
    clear()
    print("Sh5=240MB,1hr")
    print("Sh10=750MB,1hr")
    print("Sh20=250MB,24hr")
    print("Sh50=500MB,24hr")
    print("Sh100=2GB,24hr") 
    try:
        choice = int(input("Choose an option (1-5) or 0 to go back: "))
        match choice:
            case 1:
                clear()
                sh5_240MB()
            case 2:
                clear()
                sh10_750MB()
            case 3:
                clear()
                sh20_250MB()
            case 4:
                clear()
                sh50_500MB()
            case 5:
                clear()
                sh100_2GB()
            case 0:
                clear()
                mainmenu()
            case _:
                clear()
                print("Invalid Input!")
                time.sleep(2)
                Okolewa()
    except ValueError:
        clear()
        print("Invalid Input!")
        time.sleep(2)
        Okolewa()

#3.  Okolewa,1:Sh5=240MB,1hr
def sh5_240MB():
    clear()
    print("Confirm purchase of Sh5=240MB,1hr")
    print("Pay with:")
    print("1. Airtime")
    print("2. M-Pesa")
    print("3. Pay with Okoa")
    try:
        choice = int(input())
        if choice == 1:
            clear()
            print("You have paid with Airtime. Thank You")
            time.sleep(2)
            clear()
            return
        elif choice == 2:
            clear()
            print("You have paid with M-Pesa. Thank You")
            time.sleep(2)
            clear()
            return
        
        elif choice == 3:
            clear()
            print("You have paid with Okoa. Thank You")
            time.sleep(2)
            clear()
            return
        else:
            clear()
            print("Invalid Input!")
            time.sleep(3)
            sh5_240MB()

    except ValueError:
        clear()
        print("Invalid Input!")
        time.sleep(3)
        sh5_240MB()

#3.  Okolewa,2:Sh10=750MB,1hr
def sh10_750MB():
    clear()
    print("Confirm purchase of Sh10=750MB,1hr")
    print("Pay with:")
    print("1. Airtime")
    print("2. M-Pesa")
    print("3. Pay with Okoa")
    try:
        choice = int(input())
        if choice == 1:
            clear()
            print("You have paid with Airtime. Thank You")
            time.sleep(2)
            clear()
            return
        elif choice == 2:
            clear()
            print("You have paid with M-Pesa. Thank You")
            time.sleep(2)
            clear()
            return
        
        elif choice == 3:
            clear()
            print("You have paid with Okoa. Thank You")
            time.sleep(2)
            clear()
            return
        else:
            clear()
            print("Invalid Input!")
            time.sleep(3)
            sh10_750MB()

    except ValueError:
        clear()
        print("Invalid Input!")
        time.sleep(3)
        sh10_750MB()

#3.  Okolewa,3:Sh20=250MB,24hr  
def sh20_250MB():
    clear()
    print("Confirm purchase of Sh20=250MB,24hr")
    print("Pay with:")
    print("1. Airtime")
    print("2. M-Pesa")
    print("3. Pay with Okoa")
    try:
        choice = int(input())
        if choice == 1:
            clear()
            print("You have paid with Airtime. Thank You")
            time.sleep(2)
            clear()
            return
        elif choice == 2:
            clear()
            print("You have paid with M-Pesa. Thank You")
            time.sleep(2)
            clear()
            return
        
        elif choice == 3:
            clear()
            print("You have paid with Okoa. Thank You")
            time.sleep(2)
            clear()
            return
        else:
            clear()
            print("Invalid Input!")
            time.sleep(3)
            sh20_250MB()

    except ValueError:
        clear()
        print("Invalid Input!")
        time.sleep(3)
        sh20_250MB()    

#3.  Okolewa,4:Sh50=500MB,24hr
def sh50_500MB():
    clear()
    print("Confirm purchase of Sh50=500MB,24hr")
    print("Pay with:")
    print("1. Airtime")
    print("2. M-Pesa")
    print("3. Pay with Okoa")
    try:
        choice = int(input())
        if choice == 1:
            clear()
            print("You have paid with Airtime. Thank You")
            time.sleep(2)
            clear()
            return
        elif choice == 2:
            clear()
            print("You have paid with M-Pesa. Thank You")
            time.sleep(2)
            clear()
            return
        
        elif choice == 3:
            clear()
            print("You have paid with Okoa. Thank You")
            time.sleep(2)
            clear()
            return
        else:
            clear()
            print("Invalid Input!")
            time.sleep(3)
            sh50_500MB()

    except ValueError:
        clear()
        print("Invalid Input!")
        time.sleep(3)
        sh50_500MB()

#3.  Okolewa,5:Sh100=2GB,24hr
def sh100_2GB():
    clear()
    print("Confirm purchase of Sh100=2GB,24hr")
    print("Pay with:")
    print("1. Airtime")
    print("2. M-Pesa")
    print("3. Pay with Okoa")
    try:
        choice = int(input())
        if choice == 1:
            clear()
            print("You have paid with Airtime. Thank You")
            time.sleep(2)
            clear()
            return
        elif choice == 2:
            clear()
            print("You have paid with M-Pesa. Thank You")
            time.sleep(2)
            clear()
            return
        
        elif choice == 3:
            clear()
            print("You have paid with Okoa. Thank You")
            time.sleep(2)
            clear()
            return
        else:
            clear()
            print("Invalid Input!")
            time.sleep(3)
            sh100_2GB()

    except ValueError:
        clear()
        print("Invalid Input!")
        time.sleep(3)
        sh100_2GB()
    
#4. Daily
def Daily():
    clear()
    print("1:Sh99=1GB")
    print("2:Sh99=750MB+500SMS+Whatsapp")
    print("3:Sh50=300MB+150SMS+Whatsapp")
    print("4:Sh20=100MB+50SMS+Whatsapp")
    print("5:Sh10=35MB+15SMS")
    print("6:Sh5=10MB+7SMS")
    print("7:Buy for Other")
    print("0:BACK")
    try:
        choice = int(input())
        if choice == 1:
            clear()
            sh99_1GB()
        elif choice == 2:
            clear()
            sh99_750MB()
        elif choice == 3:
            clear()
            sh50_300MB()
        elif choice == 4:
            clear()
            sh20_100MB()
        elif choice == 5:
            clear()
            sh10_35MB()
        elif choice == 6:
            clear()
            sh5_10MB()  
        elif choice == 7:
            clear()
            buy_for_other()
        elif choice == 0:   
            clear()
            mainmenu()
        else:
            clear()
            print("Invalid Input!")
            time.sleep(2)
            Daily()
    except ValueError:
        clear()
        print("Invalid Input!")
        time.sleep(2)
        Daily()

#4. Daily,1:Sh99=1GB
def sh99_1GB():
    clear()
    print("Confirm purchase of Sh99=1GB")
    print("Pay with:")
    print("1. Airtime")
    print("2. M-Pesa")
    print("3. Pay with Okoa")
    try:
        choice = int(input())
        if choice == 1:
            clear()
            print("You have paid with Airtime. Thank You")
            time.sleep(2)
            clear()
            return
        elif choice == 2:
            clear()
            print("You have paid with M-Pesa. Thank You")
            time.sleep(2)
            clear()
            return
        
        elif choice == 3:
            clear()
            print("You have paid with Okoa. Thank You")
            time.sleep(2)
            clear()
            return
        else:
            clear()
            print("Invalid Input!")
            time.sleep(3)
            sh99_1GB()

    except ValueError:
        clear()
        print("Invalid Input!")
        time.sleep(3)
        sh99_1GB()

#4. Daily,2:Sh99=750MB+500SMS+Whatsapp
def sh99_750MB():
    clear()
    print("Confirm purchase of Sh99=750MB+500SMS+Whatsapp")
    print("Pay with:")
    print("1. Airtime")
    print("2. M-Pesa")
    print("3. Pay with Okoa")
    try:
        choice = int(input())
        if choice == 1:
            clear()
            print("You have paid with Airtime. Thank You")
            time.sleep(2)
            clear()
            return
        elif choice == 2:
            clear()
            print("You have paid with M-Pesa. Thank You")
            time.sleep(2)
            clear()
            return
        
        elif choice == 3:
            clear()
            print("You have paid with Okoa. Thank You")
            time.sleep(2)
            clear()
            return
        else:
            clear()
            print("Invalid Input!")
            time.sleep(3)
            sh99_750MB()

    except ValueError:
        clear()
        print("Invalid Input!")
        time.sleep(3)
        sh99_750MB()

#4. Daily,3:Sh50=300MB+150SMS+Whatsapp
def sh50_300MB():
    clear()
    print("Confirm purchase of Sh50=300MB+150SMS+Whatsapp")
    print("Pay with:")
    print("1. Airtime")
    print("2. M-Pesa")
    print("3. Pay with Okoa")
    try:
        choice = int(input())
        if choice == 1:
            clear()
            print("You have paid with Airtime. Thank You")
            time.sleep(2)
            clear()
            return
        elif choice == 2:
            clear()
            print("You have paid with M-Pesa. Thank You")
            time.sleep(2)
            clear()
            return
        
        elif choice == 3:
            clear()
            print("You have paid with Okoa. Thank You")
            time.sleep(2)
            clear()
            return
        else:
            clear()
            print("Invalid Input!")
            time.sleep(3)
            sh50_300MB()

    except ValueError:
        clear()
        print("Invalid Input!")
        time.sleep(3)
        sh50_300MB()

#4. Daily,4:Sh20=100MB+50SMS+Whatsapp
def sh20_100MB():
    clear()
    print("Confirm purchase of Sh20=100MB+50SMS+Whatsapp")
    print("Pay with:")
    print("1. Airtime")
    print("2. M-Pesa")
    print("3. Pay with Okoa")
    try:
        choice = int(input())
        if choice == 1:
            clear()
            print("You have paid with Airtime. Thank You")
            time.sleep(2)
            clear()
            return
        elif choice == 2:
            clear()
            print("You have paid with M-Pesa. Thank You")
            time.sleep(2)
            clear()
            return
        
        elif choice == 3:
            clear()
            print("You have paid with Okoa. Thank You")
            time.sleep(2)
            clear()
            return
        else:
            clear()
            print("Invalid Input!")
            time.sleep(3)
            sh20_100MB()

    except ValueError:
        clear()
        print("Invalid Input!")
        time.sleep(3)
        sh20_100MB()

#4. Daily,5:Sh10=35MB+15SMS
def sh10_35MB():
    clear()
    print("Confirm purchase of Sh10=35MB+15SMS")
    print("Pay with:")
    print("1. Airtime")
    print("2. M-Pesa")
    print("3. Pay with Okoa")
    try:
        choice = int(input())
        if choice == 1:
            clear()
            print("You have paid with Airtime. Thank You")
            time.sleep(2)
            clear()
            return
        elif choice == 2:
            clear()
            print("You have paid with M-Pesa. Thank You")
            time.sleep(2)
            clear()
            return
        
        elif choice == 3:
            clear()
            print("You have paid with Okoa. Thank You")
            time.sleep(2)
            clear()
            return
        else:
            clear()
            print("Invalid Input!")
            time.sleep(3)
            sh10_35MB()

    except ValueError:
        clear()
        print("Invalid Input!")
        time.sleep(3)
        sh10_35MB()

#4. Daily,6:Sh5=10MB+7SMS
def sh5_10MB():
    clear()
    print("Confirm purchase of Sh5=10MB+7SMS")
    print("Pay with:")
    print("1. Airtime")
    print("2. M-Pesa")
    print("3. Pay with Okoa")
    try:
        choice = int(input())
        if choice == 1:
            clear()
            print("You have paid with Airtime. Thank You")
            time.sleep(2)
            clear()
            return
        elif choice == 2:
            clear()
            print("You have paid with M-Pesa. Thank You")
            time.sleep(2)
            clear()
            return
        
        elif choice == 3:
            clear()
            print("You have paid with Okoa. Thank You")
            time.sleep(2)
            clear()
            return
        else:
            clear()
            print("Invalid Input!")
            time.sleep(3)
            sh5_10MB()

    except ValueError:
        clear()
        print("Invalid Input!")
        time.sleep(3)
        sh5_10MB()

#4. Daily,7:Buy for Other
def buy_for_other():
    clear()
    number =int(input("Please Enter other Phone Number"))
    if len(str(number)) != 10 or not str(number).isdigit():
        clear()
        print("Invalid phone number! Please enter a valid 10-digit number.")
        time.sleep(2)
        buy_for_other()
    else:
        clear()
        buy_for_other_2()
        
#4. Daily,7:Buy for Other,buy_for_other_2
def buy_for_other_2():
    clear()
    print("0:Data Plus NEW")
    print("1:Sh99=1GB")
    print("2:Sh99=750MB+500SMS+Whatsapp")
    print("3:Sh50=300MB+150SMS+Whatsapp")
    print("4:Sh20=100MB+50SMS+Whatsapp")
    print("5:Sh10=35MB+15SMS")
    print("98:MORE")
    print("0:BACK")
    try:
        choice = int(input())
        if choice == 0:
            clear()
            Data_Plus_NEW()
        elif choice == 1:
            clear()
            sh99_1GB()
        elif choice == 2:
            clear()
            sh99_750MB()
        elif choice == 3:
            clear()
            sh50_300MB()
        elif choice == 4:
            clear()
            sh20_100MB()
        elif choice == 5:
            clear()
            sh10_35MB()
        elif choice == 98:
            clear()
            _buy_for_other_MORE_()
        elif choice == 0:
            clear()
            Daily()
        else:
            clear()
            print("Invalid Input!")
            time.sleep(2)
            buy_for_other_2()




    












start()