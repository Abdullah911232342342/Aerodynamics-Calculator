import json
import os

def load_data():

    default_data = {
        "lift_wings": [],
        "lift_stab": [],
        "drag_wings": [],
        "drag_stab": [],
        "total_lift": [],
        "total_drag": []
    }
    if os.path.exists("aero_data.json"):
        with open("aero_data.json", "r") as f:
            try:
                data = json.load(f)
                for key in default_data:
                    if key not in data:
                        data[key] = []
                return data
            except:
                return default_data
    else:
        return default_data

def save_data(data):
    with open("aero_data.json", "w") as f:
        json.dump(data, f, indent=4)
def cal_density(density):
    print("\033[1;34m--Lift over an airfoil--\033[0m")
    print("Calculating Coefficient of lift")
    print("1-> Calculate density\n2-> Enter Density manually")
    density_choice = int(input())
    if density_choice == 1:
        temperature= float
        molar_mass=float
        absolute_pressure=float
        print("-Enter Temperature: (C)")
        temperature = float(input())
        while temperature<-50 or temperature>80:
            print("\033[1;31mInvalid temperature, Try again\033[0m")
            temperature = float(input())
        temperature = temperature + 273.15
        print("1-> Use atmospheric Molar mass | 2-> Enter Manually")
        molar_choice = int(input())
        while molar_choice!=1 and molar_choice!=2:
            print("\033[1;31mInvalid choice, Try again\033[0m")
            molar_choice = int(input())
        if molar_choice == 1:
            molar_mass=28.97
            print("\033[1;32mMolar Mass set as: 28.97 g/mol (atmospheric)\033[0m")
        elif molar_choice==2:
            print("--Molar mass list: \n H2=2.016 g/mol | He=4.003 g/mol | N2=28.01 g/mol | O2=32.00 g/mol | F2=38.00 g/mol | Ne=20.18 g/mol | Cl2=70.90 g/mol | Ar=39.95 g/mol | Kr=39.95 g/mol | Xe=131.29 g/mol | Rn=222 g/mol")
            print("-Enter Molar Mass from above limit or your own (2~222 g/mol)")
            molar_mass = float(input())
            while molar_mass<=2 or molar_mass>=222:
                print("\033[1;31mInvalid entry, No element exist with such molar mass, Try again\033[0m")
                molar_mass = float(input())
        print("Molar Mass saved! ")
        print("-Enter Absolute Pressure of gas (Pascal)")
        absolute_pressure = float(input())
        while absolute_pressure>120000 or absolute_pressure<1000:
            print("\033[1;31mInvalid Pressure entry, Try again\033[0m")
            absolute_pressure = float(input())
        gas_constant=8.314
        density=(absolute_pressure*(molar_mass/1000))/(gas_constant*temperature)
        print("\033[1;32mDensity Calculated", density, "kg/m^-3\033[0m")


    else:
        print("-Enter Density: Range (0.18~2 kg/m^3)")
        density = float(input())
        while density<0.18 or density>2.0:
            print("\033[1;31mInvalid entry, No gaseous element with such density exists, Try again\033[0m")

            density = float(input())
        temperature = None
    print("Density Saved!")
     #we're here

    return density, temperature

def cal_CL(CL, aoa, aoao):
    print("-Enter AOA in degrees ~(0-17) degrees: ")
    aoa = float(input())
    while aoa>17 or aoa<0:
        print("\033[1;31mIt's a STALL, Lift: ~0, Try again\033[0m")
        aoa = float(input())
    if 0 < aoa < 20:
        print("AOA in range")
        aoa_degrees=aoa
        aoa=aoa*(3.14/180)
        print("\033[1;32mAOA in Radian Calculated", aoa, " \033[0m")

        print("Enter Zero lift angle-of-attack (for asymmetric airfoils only)")
        aoao = float(input())
        while aoao<-5.0 or aoao>aoa_degrees:
            print("\033[1;31mInvalid angle-of-attack, Try again\033[0m")
            aoao = float(input())
        if aoao == 0.0:
            print("\033[4;92mAirfoil is Symmetric\033[0m")
            show_airfoil2("Asymmetric_airfoil_in_paint2.jpg")
        if aoao!=0.0:
            print("\033[4;92mAirfoil is Asymmetric\033[0m")
            show_airfoil1("Asymmetric_airfoil.jpg")
        aoao = aoao*(3.14/180)
        print("\033[1;32mAOA in Radian Calculated", aoao, " \033[0m")
        diff_aoa=aoa-aoao
        print("Enter airfoil Span for one wing")
        span = float(input())
        span=span*2
        print("\033[1;32mTotal Span (both wings): ", span, " m\033[0m")
        while span < 0 or span > 100:
            print("\033[1;31mInvalid airfoil span, Try again\033[0m")
            span = float(input())
        print("Enter airfoil chord (m)")
        chord = float(input())
        while chord > span:
            print("\033[1;31mInvalid airfoil chord, Try again\033[0m")
            chord = float(input())
        AR=span/chord
        CL=(2*3.14*diff_aoa)/(1+(2.0/AR))
    return CL, aoa, aoao, span, chord, AR

def cal_CLC(CL, temperature, is_stabilizer, velocity, CLC, Mach_num):
    if is_stabilizer!=True:
        print("Select Airspeed unit: 1-> kph | 2-> mph | 3->ms^1")
        v_unit = int(input())
        while v_unit != 1 or v_unit != 2 or v_unit != 3:
            if v_unit == 1:
                print("Unit Selected 'kph'")
                velocity = float(input())
                velocity = (velocity * 1000) / 3600
                break
            elif v_unit == 2:
                print("Unit Selected 'mph'")
                velocity = float(input())
                velocity = velocity / 2.237
                break
            elif v_unit == 3:
                print("Unit Selected 'ms^1'")
                velocity = float(input())
                break
            else:
                print("\033[1;31mInvalid Airspeed unit, Try again\033[0m")
                v_unit = int(input())
    else:
        print("\033[1;32mUsed Previously calculated Airspeed for Wings", " \033[0m")

    if is_stabilizer == True:
            print("Enter Relative Temperature of the airfoil (C)")
            temperature = float(input())
            while temperature < -50 or temperature > 80:
                print("\033[1;31mInvalid temperature, Try again\033[0m")
                temperature = float(input())
            temperature=temperature+273.15

    else:

        if temperature is None:  # here
            print("Enter Relative Temperature of the airfoil (C)")
            temperature = float(input())
            while temperature < -50 or temperature > 80:
                print("\033[1;31mInvalid temperature, Try again\033[0m")
                temperature = float(input())
            temperature=temperature+273.15
        else:
            print("\033[1;32mUsed Previous Temperature for Wings", "\033[0m")


    Mach_num = velocity / ((1.4 * 287.05 * temperature) ** 0.5)
    if is_stabilizer != True:
        #Mach_num=velocity/((1.4*287.05*temperature)**0.5)

        print("\033[1;32mCalculated Mach number: ", Mach_num, "\033[0m")
        if Mach_num<0.95:
            if Mach_num>=0.3:
                print("The flow is above incompressible range. Calculating for compressible")
                CLC=CL/(1-(Mach_num*Mach_num))**0.5 #Formula
            elif Mach_num<0.3:
                print("The flow is incompressible under MACH 0.3")
                CLC=CL
        elif Mach_num >= 0.95:
            print("Can not calculate Supersonic Speeds")
            CLC = 0
    else:
        print("\033[1;32mUsed Previous Mach number for Wings", "\033[0m")
        if Mach_num<0.95:
            if Mach_num>=0.3:
                CLC = CL / (1 - (Mach_num * Mach_num)) ** 0.5
            elif Mach_num<0.3:
                CLC = CL
        else:
            print("Can not calculate Supersonic Speeds")
            CLC = 0

    return velocity, CLC, Mach_num, temperature


def cal_lift(Lift, area, density, CL, span, chord, CLC, velocity, Mach_num, is_stabilizer):

# Issue can exist here
    area=span*chord
    print("\033[1;32mArea Calculated", area, "m\033[0m")
    if is_stabilizer!=True:
        if Mach_num<0.9:
            if Mach_num<0.3:
                #Lift=0.5*density*velocity*velocity*area*CL -- commented but also correct
                Lift = 0.5 * density * velocity * velocity * area * CLC
            elif Mach_num>=0.3:
                Lift = 0.5 * density * velocity * velocity * area * CLC
                if Mach_num>0.7:
                    print("\033[1;31mNote! The MACH number is above or equal to 0.7, calculation may vary significantly\033[0m")
                    Lift = 0.5 * density * velocity * velocity * area * CLC
            print("\033[4;92mTotal Lift Calculated against the airfoil: ", Lift, "N or", Lift/1000, "\033[0m")
        elif Mach_num>=0.9:
            print("\033[1;31mCan not calculate Supersonic Speeds, your Mach number is" ,Mach_num," \033[0m")
    else:
        Lift = 0.5 * density * velocity * velocity * area * CLC
    return Lift, velocity, area

def cal_Cd_parasite(chord, temperature, density, velocity):
    print("Enter max airfoil Thickness (m)")
    thickness=float(input())
    print("\033[1;32mUsing chord from lift: ", chord, "\033[0m")
    thickness_chord_ratio=thickness/chord

    print("    \033[1;4;34mAirfoil representation\033[0m\n")
    print("\033[93m      .........                    │\033[0m")
    print("\033[93m    ..............                 │\033[0m")
    print("\033[93m  ....................             │\033[0m")
    print("\033[93m.............................      │\033[0m", " \033[36m", thickness, "m\033[0m")
    print("\033[93m  ....................             │\033[0m")
    print("\033[93m    ..............                 │\033[0m")
    print("\033[93m                                   │\n\033[0m")
    print("\033[93m│──────────────────────────────────│\033[0m")
    print("\033[36m            ", chord, "m\033[0m")

    print(f"\033[1;32mCalculated Thickness chord Ratio:", thickness_chord_ratio, "\033[0m")
    if temperature is None: #here
        print("Enter Relative Temperature of the airfoil")
        temperature = float(input())
        temperature=temperature+273.15

    print("Calculating Viscosity: ")
    part1=(288.15+110.4)/(temperature+110.4)
    part2=(temperature/288.15)**1.5
    viscosity= 1.7894 * 10**-5 * part1* part2
    print(f"\033[1;32mCalculated Viscosity:", viscosity, "kg/m.s\033[0m")

    Reynolds_num=(density*velocity*chord)/viscosity
    print(f"\033[1;32mCalculated Reynolds number: ", Reynolds_num, "\033[0m\n")
    if Reynolds_num<500000:
        print("Flow is in Laminar Region")
        cf=1.328/(Reynolds_num)**0.5
        print(f"\033[1;32mCalculated Skin Friction coefficient: ", cf, "\033[0m\n")

    elif Reynolds_num>=500000:
        print("Flow is in Turbulent Region")
        cf=0.074/(Reynolds_num)**0.2
        print(f"\033[1;32mCalculated Skin Friction coefficient: ", cf, "\033[0m\n")

    cd_parasite=2*cf*(1+(2*(thickness/chord)))
    return cd_parasite

def cal_cd_induced(CLC, AR):
    oswald_efficiency=1/(1+0.005*3.14*AR)
    induced_drag=(CLC*CLC)/(3.14*AR*oswald_efficiency)
    return induced_drag

def total_drag(cd_parasite, induced_drag, density, velocity, area):
    Drag_coefficient=cd_parasite+induced_drag
    Drag_force=0.5*density*velocity*velocity*Drag_coefficient*area
    return Drag_force, Drag_coefficient

def cal_cl_auto(CL, aoa, aoao, temperature, is_stabilizer,
                velocity, CLC, Mach_num,
                iteration, span, chord, AR):

    # Convert AOA to radians
    aoa = aoa * (3.14 / 180)

    # FIRST ITERATION ONLY
    if iteration == 1:

        # Zero-lift angle conversion
        aoao = aoao * (3.14 / 180)

        # Geometry inputs
        print("Enter airfoil Span for one wing")
        span = float(input())

        while span < 0 or span > 100:
            print("\033[1;31mInvalid airfoil span, Try again\033[0m")
            span = float(input())

        print("\033[1;32mTotal Span:", span, "m\033[0m")

        print("Enter airfoil chord (m)")
        chord = float(input())

        while chord <= 0 or chord > span:
            print("\033[1;31mInvalid airfoil chord, Try again\033[0m")
            chord = float(input())

        # Aspect Ratio
        AR = span / chord

        print("\033[1;32mAspect Ratio:", AR, "\033[0m")

        # Velocity input
        print("Select Airspeed unit:")
        print("1-> kph")
        print("2-> mph")
        print("3-> ms^-1")

        v_unit = int(input())

        while v_unit != 1 and v_unit != 2 and v_unit != 3:
            print("\033[1;31mInvalid Airspeed unit, Try again\033[0m")
            v_unit = int(input())

        if v_unit == 1:
            print("Unit Selected 'kph'")
            velocity = float(input("Enter Velocity: "))
            velocity = (velocity * 1000) / 3600

        elif v_unit == 2:
            print("Unit Selected 'mph'")
            velocity = float(input("Enter Velocity: "))
            velocity = velocity / 2.237

        elif v_unit == 3:
            print("Unit Selected 'ms^-1'")
            velocity = float(input("Enter Velocity: "))
        print("\033[1;32mCalculated Velocity: ", velocity, "\033[0m")
        # Temperature input
        if temperature==None:
            print("Enter Relative Temperature of the airfoil (C)")
            temperature = float(input())

            while temperature < -50 or temperature > 80:
                print("\033[1;31mInvalid temperature, Try again\033[0m")
                temperature = float(input())
            temperature = temperature + 273.15

    diff_aoa = aoa - aoao

    # Lift coefficient
    CL = (2 * 3.14 * diff_aoa) / (1 + (2.0 / AR))

    print("\033[1;32mCalculated CL:", CL, "\033[0m")

    # Mach number
    Mach_num = velocity / ((1.4 * 287.05 * temperature) ** 0.5)

    print("\033[1;32mCalculated Mach number:",Mach_num, "\033[0m")

    # Compressibility correction
    if Mach_num < 0.95:

        if Mach_num >= 0.3:
            print("Flow is compressible")

            CLC = CL / ((1 - (Mach_num * Mach_num)) ** 0.5)

        else:
            print("Flow is incompressible under MACH 0.3")

            CLC = CL

    else:
        print("\033[1;31mCannot calculate Supersonic Speeds\033[0m")

        CLC = 0

    return CL,aoa,aoao,span,chord,AR,velocity,CLC,Mach_num,temperature

density= 0.0
molar_mass=0.0
absolute_pressure=0.0

CL= 0.0
aoa= 0.0
aoao= 0.0

area= 0.0
Lift=0.0

span=0.0
chord=0.0

temperature=0.0
velocity=0.0

cd_parasite=0.0
AR=0.0
CLC=0.0

#-----

CL_stab= 0.0
aoa_stab= 0.0
aoao_stab= 0.0

area_stab= 0.0
Lift_stab=0.0

span_stab=0.0
chord_stab=0.0

CLC_stab= 0.0
Mach_num_stab=0.0
#----
AR_stab=0.0

parasite_drag=0.0
parasite_drag_stab=0.0

induced_drag=0.0
induced_drag_stab=0.0

Drag_coefficient_wings=0.0
Drag_coefficient_stab=0.0

Drag_force_wings=0.0
Drag_force_stab=0.0

total_lift=0.0
total_drag_force=0.0
prev_lift=0

import time
import sys

print("\033[1;32mInitializing Aerodynamics Engine...\033[0m")

for i in range(101):
    sys.stdout.write(f"\rProgress: [{'█' * (i//5):20}] {i}%")
    sys.stdout.flush()
    time.sleep(0.02)


print("\n\033[1;32mInitialization Complete!\033[0m")

print(f"\033[3;93m\n---(Welcome to AeroScope)---\033[0m")
print(f"\033[1;93m\t---(Your Aerodynamics Performance Engine)---\033[0m\n")
print("\033[1;36mBy: \033[0m")
print("\t\033[3;2;36mSylolabs\033[0m")

liftrun =False

CLC= 0.0
count=0
stab_count=0

count_drag=0

data = load_data()

Lift_wings_list = data["lift_wings"]
Lift_stab_list = data["lift_stab"]
total_lift_list = data["total_lift"]

Drag_wings_list = data["drag_wings"]
Drag_stab_list = data["drag_stab"]
Total_drag_list = data["total_drag"]

record_id_list=[]

stab_record =False

Mach_num=0.0

is_stabilizer= False


import tkinter as tk
from PIL import Image, ImageTk
import threading


def show_airfoil1(image_file):

    def window():
        root = tk.Tk()
        root.title("Asymmetric_airfoil.jpg")

        root.lift()
        root.attributes('-topmost', True)
        root.after(100, lambda: root.attributes('-topmost', False))


        img = Image.open("Asymmetric_airfoil.jpg")
        photo = ImageTk.PhotoImage(img)

        label = tk.Label(root, image=photo)
        label.image = photo
        label.pack()

        root.after(5000, root.destroy)
        root.mainloop()

    threading.Thread(target=window, daemon=True).start()



def show_airfoil2(Asymmetric_airfoil_in_paint2):

    def window():
        root = tk.Tk()
        root.title("Asymmetric_airfoil_in_paint2.jpg")

        root.lift()
        root.attributes('-topmost', True)
        root.after(100, lambda: root.attributes('-topmost', False))

        img = Image.open("Asymmetric_airfoil_in_paint2.jpg")
        photo = ImageTk.PhotoImage(img)

        label = tk.Label(root, image=photo)
        label.image = photo
        label.pack()

        root.after(5000, root.destroy)
        root.mainloop()

    threading.Thread(target=window, daemon=True).start()


while 1!=0:

    print("\n\033[1;33mEnter your choice: \033[0m")
    print("\033[1;36m1-> Calculate Lift over an airfoil (using Lifting-line Theory)\033[0m")
    print("\033[1;36m2-> Calculate Drag over an airfoil\033[0m")
    print("\033[1;36m3-> Calculate Lift for Variable Angle of Attack\033[0m")
    print("\033[1;36m7-> View all Lift/ Drag Records\033[0m")
    print("\033[1;36m8-> About the Application\033[0m")
    print("\033[1;36m9-> Exit\033[0m")
    try:
        choice = int(input())
    except:
        print("\033[1;31mInvalid Input\033[0m")
        continue
    if choice == 1:
        import time
        liftrun=True
        is_stabilizer=False
        density, temperature =cal_density(density)
        print("Calculating Coefficient of Lift")
        CL, aoa, aoao, span, chord, AR =cal_CL(CL, aoa, aoao)
        velocity, CLC, Mach_num, temperature= cal_CLC(CL, temperature, is_stabilizer, velocity, CLC, Mach_num)
        print("\033[1;32mCalculated Coefficient of Lift: ",CLC,"\033[0m")
        #print("CL: ", CL, "\n")
        Lift_wings, velocity, area= cal_lift(Lift, area, density, CL, span, chord, CLC, velocity, Mach_num, is_stabilizer)
        #print("Total Lift:", Lift, "N\n", "OR", Lift/1000, "KN\n")
        # Replaces the last two lines
        Lift_wings_list.append(Lift_wings)
        data["lift_wings"] = Lift_wings_list

        save_data(data)
        Drag_wings_list.append("NULL")
        Drag_stab_list.append("NULL")
        Total_drag_list.append("NULL")
        count=count+1
        print("Would you like to calculate lift for horizontal stabilizers? Y-> Yes")
        hor_choice = str(input())
        if hor_choice=="Y":
            is_stabilizer=True

            print("Fill the required entries: ")
            CL_stab, aoa_stab, aoao_stab, span_stab, chord_stab, AR_stab = cal_CL(CL_stab, aoa_stab, aoao_stab)
            velocity, CLC_stab, Mach_num, temperature = cal_CLC(CL_stab, temperature, is_stabilizer, velocity, CLC_stab, Mach_num)
            print("CL calculated for stabilizer: ", CLC_stab)
            Lift_stab, velocity, area_stab = cal_lift(Lift_stab, area_stab, density, CL_stab, span_stab, chord_stab, CLC_stab, velocity, Mach_num, is_stabilizer)
            print("\033[4;92mCalculated Lift for stabilizer:  ", Lift_stab,  "N or ", Lift_stab/1000, "kN\033[0m")
            Lift_stab_list.append(Lift_stab)
            data["lift_stab"] = Lift_stab_list
            save_data(data)
            total_lift=Lift_wings+Lift_stab
            print("\033[4;92mTotal Calculated Lift of all the lifting Surfaces: ", total_lift, "N or ", total_lift/1000, "kN\033[0m")
            total_lift_list.append(total_lift)
            data["total_lift"] = total_lift_list
            save_data(data)
            stab_record=True
        else:
            print("Back to main menu")
            Lift_stab_list.append("NULL")
            total_lift_list.append("NULL")
            data["lift_stab"] = Lift_stab_list
            data["total_lift"] = total_lift_list
            save_data(data)


    elif choice == 2:
        if liftrun == False:
            print("\033[1;31mCalculate Lift first\033[0m")

        else:
            # ===== WING DRAG =====
            print("Calculate Drag over an airfoil, through Calculated lift: ", total_lift_list, "kn")

            cd_parasite = cal_Cd_parasite(chord, temperature, density, velocity)
            print("\033[1;32mCalculated Profile Parasite Drag coefficient:", cd_parasite, "\033[0m")

            parasite_drag = cd_parasite
            induced_drag = cal_cd_induced(CLC, AR)

            print("\033[1;32mCalculated Induced Drag coefficient:", induced_drag, "\033[0m")

            Drag_force, Drag_coefficient = total_drag(parasite_drag, induced_drag, density, velocity, area)

            Drag_coefficient_wings = Drag_coefficient
            Drag_force_wings = Drag_force

            print("\033[1;32mCalculated total Drag coefficient:", Drag_coefficient_wings, "\033[0m")
            print("\033[4;92mTotal Calculated Drag force of your 3D airfoil: ", Drag_force_wings, "N or ",
                  Drag_force_wings / 1000, " kN\033[0m")

            Drag_wings_list[-1] = Drag_force_wings
            data["drag_wings"] = Drag_wings_list
            save_data(data)

            stab_count = stab_count + 1
            prev_lift = total_lift

            # ===== STABILIZER OPTION =====
            print("Do you want to calculate Drag force for Horizontal Stabilizers? Y-> Yes")
            hor_choice = str(input())

            if hor_choice == "Y" or hor_choice == "y":

                if stab_record == True:

                    print("Enter the required things")

                    cd_parasite = cal_Cd_parasite(chord_stab, temperature, density, velocity)
                    print("\033[1;32mCalculated Parasite Drag: ", cd_parasite, "\033[0m")

                    parasite_drag_stab = cd_parasite
                    induced_drag = cal_cd_induced(CLC_stab, AR_stab)
                    print("\033[1;32mCalculated Induced Drag: ", induced_drag, "\033[0m")

                    induced_drag_stab = induced_drag

                    Drag_force, Drag_coefficient_stab = total_drag(
                        parasite_drag_stab,
                        induced_drag_stab,
                        density,
                        velocity,
                        area_stab
                    )

                    Drag_force_stab = Drag_force

                    print("\033[1;32mCalculated total Drag coefficient:", Drag_coefficient_stab, "\033[0m")
                    print("\033[4;92mCalculated Drag force of your 3D stabilizers: ", Drag_force_stab, "N or ",
                          Drag_force_stab / 1000, " kN\033[0m")

                    Drag_stab_list[-1] = Drag_force_stab
                    data["drag_stab"] = Drag_stab_list

                    total_drag_force = Drag_force_wings + Drag_force_stab
                    print("\033[4;92mTotal Calculated Drag Force: ", total_drag_force, "N or", total_drag_force/100," kN\033[0m")

                    Total_drag_list[-1] = total_drag_force
                    data["total_drag"] = Total_drag_list

                    save_data(data)

                else:
                    print("\033[1;31mCalculate the Stabilizers Lift First\033[0m")

            else:
                # IMPORTANT FIX: keep list alignment WITHOUT strings
                Drag_stab_list[-1] = None
                Total_drag_list[-1] = None
                data["drag_stab"] = Drag_stab_list
                data["total_drag"] = Total_drag_list
                save_data(data)
                print("Back to main menu")

    elif choice==3:
        print("The Results of AOA calculations will not be Saved and are solely for estimation purposes!")
        aoa_list=[]
        cur_aoa=0.0
        is_stabilizer=False
        print("Enter AOA values")
        aoa_num=int(input())
        if aoa_num>0 and aoa_num<10:
            for i in range(aoa_num):
                print("Enter value for AOA in degrees: ", i+1)
                aoa_val=float(input())
                while aoa_val<0 or aoa_val>17:
                    print("\033[1;31mIt is a Stall, Enter AOA again in degrees\033[0m")
                    aoa_val=float(input())
                aoa_list.append(aoa_val)
            print("Enter Zero lift Angle of Attack:")
            zero_aoa=float(input())
            while zero_aoa<-5.0 or zero_aoa>aoa_val:
                print("\033[1;31mInvalid entry, Try again\033[0m")
                zero_aoa = float(input())
            density, temperature = cal_density(density)
            for i in range(len(aoa_list)):
                cur_aoa=aoa_list[i]
                CL, cur_aoa, zero_aoa, span, chord, AR , velocity, CLC, Mach_num, temperature =cal_cl_auto(CL, cur_aoa, zero_aoa, temperature, is_stabilizer,velocity, CLC, Mach_num, i+1, span, chord, AR)
                area=span*chord
                Lift = 0.5 * density * velocity * velocity * area * CLC
                print("\033[4;92Calculated Lift, ", Lift, "N or ", Lift/1000, "kN\033[0m")
    elif choice==8:

        print("\033[1;36m==============================================\033[0m")
        print("\033[1;36m      AERODYNAMICS PERFORMANCE ENGINE\033[0m")
        print("\033[1;36m==============================================\033[0m\n")

        print("\033[1;36mApplication Name:\033[0m")
        print("\t\033[1;96mAeroScope\033[0m\n")
        print("\033[1;36mCreated and Coded By:\033[0m")
        print("\t\033[1;96mAbdullah Usman\033[0m\n")

        print("\033[1;33mProject Description:\033[0m")
        print("This software provides approximate aerodynamic")
        print("calculations for educational, hobbyist, and")
        print("preliminary design purposes.")
        print("It is intended for RC aircraft, model aircraft,")
        print("student projects, and basic aerodynamic studies.\n")

        print("\033[1;31mIMPORTANT DISCLAIMER:\033[0m")
        print("\033[1;31m- Results are approximations only.\033[0m")
        print("\033[1;31m- Do NOT use for real aircraft certification.\033[0m")
        print("\033[1;31m- Do NOT use for safety-critical decisions.\033[0m")
        print("\033[1;31m- Real aerodynamic behavior may differ due to\033[0m")
        print("\033[1;31m  turbulence, flow separation, stall effects,\033[0m")
        print("\033[1;31m  airfoil geometry, surface roughness, weather,\033[0m")
        print("\033[1;31m  and many other factors.\033[0m")
        print("\033[1;31m- The developer assumes no responsibility for\033[0m")
        print("\033[1;31m  damages resulting from use of this software.\033[0m\n")

        print("\033[1;33mCurrent Features:\033[0m")
        print("- Air Density Calculation")
        print("- Coefficient of Lift (CL)")
        print("- Compressibility Correction")
        print("- Mach Number Calculation")
        print("- Wing Lift Estimation")
        print("- Horizontal Stabilizer Lift Estimation")
        print("- Parasite Drag Estimation")
        print("- Induced Drag Estimation")
        print("- Total Drag Estimation")
        print("- Lift and Drag Record Storage")
        print("- Multi-AOA Analysis\n")

        print("\033[1;32mAerodynamic Models / Formulae Used:\033[0m")
        print("- Ideal Gas Law")
        print("    rho = (P*M)/(R*T)\n")

        print("- Lifting Line Theory")
        print("    CL = (2*pi*(alpha-alpha0))")
        print("         /(1 + 2/AR)\n")

        print("- Mach Number")
        print("    M = V/sqrt(gamma*R*T)\n")

        print("- Prandtl-Glauert Compressibility Correction")
        print("    CLc = CL/sqrt(1-M^2)\n")

        print("- Lift Equation")
        print("    L = 0.5*rho*V^2*S*CL\n")

        print("- Reynolds Number")
        print("    Re = (rho*V*c)/mu\n")

        print("- Laminar Skin Friction")
        print("    Cf = 1.328/sqrt(Re)\n")

        print("- Turbulent Skin Friction")
        print("    Cf = 0.074/(Re^0.2)\n")

        print("- Induced Drag")
        print("    CDi = CL^2/(pi*AR*e)\n")

        print("- Total Drag")
        print("    D = 0.5*rho*V^2*S*CD\n")

        print("\033[1;33mVersion:\033[0m 1.0")
        print("\033[1;33mLanguage:\033[0m Python")
        print("\033[1;33mLines of Code:\033[0m ~915")
        print("\033[1;33mDevelopment Model:\033[0m Incremental\n")
        print("\033[1;36mFurther incremental updates for the software will be released\033[0m")
        print("\033[1;36mThank you for using and trusting the software!\033[0m")
        print("\033[1;36mMy email: \033[5;36mmabdullahusman06@gmail.com\033[0m")

        print("\033[1;36mFly safe and keep experimenting.\033[0m")
        print("\033[1;36mRegards,\n\t M. Abdullah Usman.\033[0m")



        print("\033[1;33m---------------------------------\033[0m")

    elif choice == 7:
        if len(Lift_wings_list) == 0:
            print("No Lift in Record!")
        else:
            print("Lift(s) in Record!")

            record_count = min(
                len(Lift_wings_list),
                len(Lift_stab_list),
                len(total_lift_list),
                len(Drag_wings_list),
                len(Drag_stab_list),
                len(Total_drag_list)
            )

            for i in range(record_count):
                print("\033[1;33mRecord", i + 1, "\033[0m")

                print("Wing Lift:", Lift_wings_list[i], "N")

                if Lift_stab_list[i] != "NULL":
                    print("Stabilizer Lift:", Lift_stab_list[i], "N")

                    if total_lift_list[i] != "NULL":
                        print("Total Lift:", total_lift_list[i], "N or",
                              total_lift_list[i] / 1000, "kN")
                else:
                    print("Stabilizer Lift: Not Calculated")

                if Drag_wings_list[i] != "NULL":
                    print("Wing Drag:", Drag_wings_list[i], "N")
                else:
                    print("Wing Drag: Not Calculated")

                if Drag_stab_list[i] != "NULL":
                    print("Stabilizer Drag:", Drag_stab_list[i], "N")

                    if Total_drag_list[i] != "NULL":
                        print("Total Drag:", Total_drag_list[i], "N")
                else:
                    print("Stabilizer Drag: Not Calculated")

                print("-----------------------------------")

            print("To Delete any record, Enter D else any Key")
            delete_confirmation1 = input()

            if delete_confirmation1 == "D" or delete_confirmation1 == "d":
                print("Enter Record ID to delete:")

                try:
                    record_id = int(input()) - 1

                    if 0 <= record_id < record_count:

                        print("Record Found")

                        if total_lift_list[record_id] != "NULL":
                            print("Lift:", total_lift_list[record_id], "N")
                        else:
                            print("Lift: Not Calculated")

                        if Total_drag_list[record_id] != "NULL":
                            print("Drag:", Total_drag_list[record_id], "N")
                        else:
                            print("Drag: Not Calculated")

                        print("\033[1;31mAre you sure? Y -> Yes\033[0m")
                        confirm = input()

                        if confirm == "Y" or confirm == "y":
                            Lift_wings_list.pop(record_id)
                            Lift_stab_list.pop(record_id)
                            total_lift_list.pop(record_id)
                            Drag_wings_list.pop(record_id)
                            Drag_stab_list.pop(record_id)
                            Total_drag_list.pop(record_id)

                            data["lift_wings"] = Lift_wings_list
                            data["lift_stab"] = Lift_stab_list
                            data["total_lift"] = total_lift_list
                            data["drag_wings"] = Drag_wings_list
                            data["drag_stab"] = Drag_stab_list
                            data["total_drag"] = Total_drag_list

                            save_data(data)

                            print("Record Deleted Successfully")

                    else:
                        print("Invalid Record ID")

                except:
                    print("Invalid Input")

            else:
                print("Back to main menu")

    elif choice==9:
        data["lift_wings"] = Lift_wings_list
        data["lift_stab"] = Lift_stab_list
        data["drag_wings"] = Drag_wings_list
        data["drag_stab"] = Drag_stab_list
        data["total_lift"] = total_lift_list
        data["total_drag"] = Total_drag_list

        save_data(data)
        break
    else:
        print("\033[1;31mInvalid entry, Try again\033[0m")

print("\033[1;32mSaving the Records...\033[0m")

for i in range(101):
    sys.stdout.write(f"\rProgress: [{'█' * (i//5):20}] {i}%")
    sys.stdout.flush()
    time.sleep(0.02)

print("\n\033[1;32mPROGRAM TERMINATED\033[0m")