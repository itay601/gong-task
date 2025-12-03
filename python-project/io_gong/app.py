"""
This is the App entry point
"""
from datetime import timedelta, time
from typing import List, Tuple
from .utils.data_from_csv import Calendar
import sys


def find_available_slots(person_list: List[str], event_duration: timedelta) -> List[Tuple[time, time]]:
    cal = Calendar()
    return cal.find_available_slots(person_list, event_duration)



LOGO = """                                    //
                      *///.      .////*         ,*.
                     ,///////***////////,   *//////
      ./////*,,,,,. *///////////////////////////////
        ,///////////////////////////////////////////          ,,
         *//////////////////////////////////////////////////////.
          .////////////////////////////////////////////////////.
     *////////////////////////////////////////////////////////,
 ///////////////////**#@@@@@@@@@@%///////*/%@@@@@@@@@#/*/////(@@@@@       @@@@@@       &@@@@@@@@@@@/
  .///////////////*%@@@@@@@@@@@@@@%*////%@@@@@@@@@@@@@@@#*///(@@@@@@#     @@@@@@   ,@@@@@@@@@@@@@@@@
     *////////////&@@@@&/*/////////////@@@@@%*////*/&@@@@%*//#@@@@@@@@/   @@@@@@  .@@@@@@.       ,,.
      .//////////%@@@@&*///((((((((//*&@@@@%*//////*(@@@@@(*/%@@@@@@@@@@# @@@@@/  @@@@@@   ,########
     .///////////&@@@@%*/*/&@@@@@@@(*/@@@@@#*//////*(@@@@@(*/&@@@@ (@@@@@@@@@@@.  @@@@@@   /@@@@@@@@
    *////////////%@@@@@/*//***%@@@@(/*#@@@@@//////*/&@@@@%*//@@@@@  .%@@@@@@@@@.  @@@@@@*      @@@@@
  .///////////////%@@@@@@%(((#@@@@&///*#@@@@@@#((%@@@@@@#*/*(@@@@@    /@@@@@@@@.  .&@@@@@@@@(%@@@@@@
///////////////////*#@@@@@@@@@@@@@%/////*(&@@@@@@@@@@&(*///*#@@@@@       @@@@@@.     (@@@@@@@@@@@@@@
          .////////////*********////////////********////////*****/
           ./////////////////////////////////////////////.
          ./////////////////////////////////////////////.
         *//////////////////////////////////////////////.
        ,/////////*  *////////,/////////////////////////.
       ///////,,      ,/////*    *////////*        ,,,*/.
      *///**.           */.        ,////*.
    ,//*                              *,                                                            """


def main():
    """Main entry point for the application"""
    print(LOGO)
    print("\n\n")
    print("Your goal is to design and create a simple Calendar in Python. You can replace this main function with your own code.")
    print("Please see README.md")
    #####################################
    # my changes start here
    slots = find_available_slots(["Alice", "Jack"], timedelta(minutes=60))
    if(slots==[]):
        print("No available slots found for Alice and Jack for 60 minutes")
    for s, e in slots:
        print(f"Meeting can start between: {s} - {e}")
    # end here
    sys.exit(0)
    #sys.exit(1)




if __name__ == "__main__":
    main()
