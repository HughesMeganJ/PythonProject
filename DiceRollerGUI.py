#Import req. libraries
#I still have to import the builtins - this is a personal issue unresolved with VSCode. 
from builtins import max, min, int, range 
import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
import random

# CREATE DICE ROLLER CLASS
class DiceRollerApp:
    def __init__(self, root):
         # Initialize the GUI window
        self.root = root
        self.root.title("Python GUI Dice Roller")
        # Set window size and simulation status
        self.root.geometry("500x800")
        self.root.resizable(True, True)
        
        # Load background image
        self.background_image = Image.open("GUIbackground.jpg")
        self.background_image = self.background_image.resize((500, 800))
        self.background_photo = ImageTk.PhotoImage(self.background_image)

        # Display background image
        self.background_lbl = tk.Label(
            self.root,
            image=self.background_photo
        )
        self.background_lbl.place(x=0, y=0, relwidth=1, relheight=1)

        # Color palette
        self.colors = {
            "background": "#D9D4F5",       # light lavender (frames behind the dice/ability sections)
            "panel": "#D9D4F5",            # light lavender cards
            "panel_light": "#4A3F8C",      # buttons stay darker so white button text is readable
            "text": "#1E1240",             # darkest purple
            "gold": "#1E1240",             # headings, darkest purple
            "purple": "#3B2478",           # slightly brighter purple for LVL 
            "button": "#5B6FD6",           # roll button
            "button_hover": "#5A9675",
            "total": "#BFE3FF",            # stays light so it contrasts with the dark panel background
            "input": "#F5EEDC",
            "input_text": "#29243D"
        }

        # Character info - Hard coded for now, but could be extended to allow user input later 

        self.character_name = "Astraea"
        self.character_level = 5
        self.character_class = "Sorcerer"

        # Character ability modifiers - again, hard coded for now, but could be extended to allow user input
        self.character_modifiers = {
            "STR": 3,
            "DEX": 2,
            "CON": 2,
            "INT": 0,
            "WIS": 1,
            "CHA": 4
        }

        # Calculate proficiency bonus based on character level
        self.proficiency_bonus = 2 + (self.character_level - 1) // 4

        # Configure window background color
        self.root.configure(bg=self.colors["background"])

        # Configure GUI styles
        self.style = ttk.Style()
        self.style.theme_use("clam")

        # Configure styles for widgets
        self.style.configure(
            "TLabel",
            background=self.colors["background"],
            foreground=self.colors["text"],
            font=("Bitstream Charter", 11)
        )

        # Set title and character label styles
        self.style.configure(
            "Title.TLabel",
            background=self.colors["background"],
            foreground=self.colors["gold"],
            font=("Bitstream Charter", 18, "bold")
        )

        # Set frame styles
        self.style.configure(
            "Character.TLabel",
            background=self.colors["background"],
            foreground=self.colors["purple"],
            font=("Bitstream Charter", 12, "bold")
        )
        
        # Set button styles and hover effects
        self.style.configure(
            "TLabelFrame",
            background=self.colors["panel"],
            foreground=self.colors["gold"],
            bordercolor=self.colors["gold"],
            borderwidth=2,
            relief="groove"
        )

        # Set dropdown and spinbox styles
        self.style.configure(
            "TLabelFrame.Label",
            background=self.colors["panel"],
            foreground=self.colors["gold"],
            font=("Bitstream Charter", 13, "bold")
        )

        # Configure styles for buttons and input fields
        self.style.configure(
            "TButton",
            background=self.colors["button"],
            foreground="#FFFFFF",
            font=("Bitstream Charter", 13, "bold"),
            bordercolor=self.colors["gold"],
            borderwidth=2,
            padding=8
        )

        #Create the hover and pressed states for the button
        self.style.map(
            "TButton",
            background=[
                ("active", self.colors["button_hover"]),
                ("pressed", self.colors["purple"])
            ]
        )


        #  configure TCombobox styling 
        self.style.configure(
            "TCombobox",
            fieldbackground=self.colors["input"],
            background=self.colors["panel_light"],
            foreground=self.colors["input_text"],
            arrowcolor=self.colors["gold"],
            padding=4
        )


        # Configure styles for readonly Combobox and Spinbox widgets
        self.style.map(
            "TCombobox",
            fieldbackground=[("readonly", self.colors["input"])],
            foreground=[("readonly", self.colors["input_text"])]
        )

        #Holy smoke more configuration 
        #style the number box with the up/down arrows so it matches the Combobox colors.
        self.style.configure(
            "TSpinbox",
            fieldbackground=self.colors["input"],
            background=self.colors["panel_light"],
            foreground=self.colors["input_text"],
            padding=4
        )

        #add check box for proficiency 
        self.style.configure(
            "TCheckbutton",
            background=self.colors["panel"],
            foreground=self.colors["text"],
            font=("Bitstream Charter", 11)
        )
        #Call the widgets to create them in the GUI with self. 
        self.create_widgets()


# CREATE GUI WIDGETS
    def create_widgets(self):
        # Create title and character information
        title_lbl = ttk.Label(
            self.root,
            text="🎲 Advanced Dice Roller 🎲",
            style="Title.TLabel"
        )
        title_lbl.pack(pady=(15, 8))

        # Character information
        self.character_lbl = ttk.Label(
            self.root,
            text=f"{self.character_name} | Level "
                 f"{self.character_level} {self.character_class}",
            style="Character.TLabel"
        )
        self.character_lbl.pack(pady=(0, 12))

        # Settings frame
        settings_frame = ttk.LabelFrame(
            self.root,
            text="                                                      ✦ Settings ✦      ",
            padding=12
        )

        # Pack the settings frame with padding and fill options
        settings_frame.pack(
            pady=5,
            fill="x",
            padx=20
        )

        # Dice type/sides defintino
        ttk.Label(
            settings_frame,
            text="Dice Type (Sides):"
        ).grid(row=0, column=0, sticky="w", pady=6)


        # Create dice type selection
        self.dice_type = ttk.Combobox(
            settings_frame,
            values=["4", "6", "8", "10", "12", "20", "100"],
            width=12,
            state="readonly"
        )

        # Set default dice type
        self.dice_type.set("20")
        self.dice_type.grid(row=0, column=1, padx=8, pady=6)

        # Number of dice
        ttk.Label(
            settings_frame,
            text="Number of Dice:"
        ).grid(row=1, column=0, sticky="w", pady=6)

        # Number of dice selection spinbox
        self.dice_count = ttk.Spinbox(
            settings_frame,
            from_=1,
            to=20,
            width=12,
            state="readonly"
        )
       # Set default dice quantity
        self.dice_count.set("1")
        self.dice_count.grid(row=1, column=1, padx=8, pady=6)

        # Create ability selection
        ttk.Label(
            settings_frame,
            text="Roll Type:"
        ).grid(row=2, column=0, sticky="w", pady=6)

        # Ability roll type selection combobox 
        #Pulls the roll type from above based on drop down menu 
        self.roll_type = ttk.Combobox(
            settings_frame,
            values=["STR", "DEX", "CON", "INT", "WIS", "CHA"],
            width=12,
            state="readonly"
        )

        #Set default roll type to Constuition 
        self.roll_type.set("CON")
        self.roll_type.grid(row=2, column=1, padx=8, pady=6)

        # Advantage / disadvantage selection
        ttk.Label(
            settings_frame,
            text="Roll Mode:"
        ).grid(row=3, column=0, sticky="w", pady=6)

        # Roll mode selection combobox 
        self.roll_mode = ttk.Combobox(
            settings_frame,
            values=[
                "Normal",
                "Advantage (Highest)",
                "Disadvantage (Lowest)"
            ],
            width=19,
            state="readonly"
        )
        #Set default roll mode to Normal roll - not adv/dis
        self.roll_mode.set("Normal")
        self.roll_mode.grid(
            row=3, column=1, padx=8, pady=6
        )

        #checkbox widget 
        self.proficient = tk.BooleanVar(value=False)
        self.prof_check = ttk.Checkbutton(
            settings_frame,
            text=f"Proficient (+{self.proficiency_bonus})",
            variable=self.proficient
        )
        self.prof_check.grid(row=4, column=0, columnspan=2, sticky="w", pady=6)
        # Roll button /click here to roll your dice 
        self.roll_btn = ttk.Button(
            self.root,
            text="      ✦  ROLL DICE  ✦      ",
            command=self.roll_dice
        )
        #Pad out buttons 
        self.roll_btn.pack(
            pady=15,
            ipadx=20,
            ipady=5
        )

        # Results frame
        self.results_frame = ttk.LabelFrame(
            self.root,
            text="                                                      ✦ Results ✦      ",
            padding=12
        )

        # Pack the results frame with padding and fill options
        self.results_frame.pack(
            pady=(0, 15),
            fill="both",
            expand=True,
            padx=20
        )

        # Pre-roll screen/output 
        self.individual_lbl = tk.Label(
            self.results_frame,
            text="Ready to roll!",
            font=("Bitstream Charter", 12),
            bg=self.colors["panel"],
            fg=self.colors["text"],
            justify="center",
            wraplength=330,
            padx=5,
            pady=8
        )

        # Pack the individual rolls label with padding and fill options
        self.individual_lbl.pack(
            pady=8,
            fill="x"
        )

        # Decorative divider 
        self.divider_lbl = tk.Label(
            self.results_frame,
            text="━━━━━━━━━━━━━━━━",
            font=("Bitstream Charter", 12),
            bg=self.colors["panel"],
            fg=self.colors["gold"]
        )
        self.divider_lbl.pack(pady=3)

        # Print/show roll results 
        self.total_lbl = tk.Label(
            self.results_frame,
            text="Final Total:  ",
            font=("Bitstream Charter", 17, "bold"),
            bg=self.colors["panel_light"],
            fg=self.colors["total"],
            padx=10,
            pady=10,
            relief="groove",
            borderwidth=2
        )
        # Pack the final total label with padding and fill options
        self.total_lbl.pack(
            pady=8,
            fill="x"
        )

    # ROLL DICE FUNCTION
    # Check if simulation is over
    def roll_dice(self):
        try:
            # Get dice settings
            sides = int(self.dice_type.get())
            count = int(self.dice_count.get())

            # Get selected ability modifier
            roll_type = self.roll_type.get()
            # Add proficiency bonus if checked
            ability_mod = self.character_modifiers[roll_type]
            prof = self.proficiency_bonus if self.proficient.get() else 0
            modifier = ability_mod + prof

             # Get selected roll mode
            roll_mode = self.roll_mode.get()

             # Generate random dice rolls
            rolls = [
                random.randint(1, sides)
                for _ in range(count)
            ]

             # Apply selected roll mode

            #Store nat roll so if it's a nat 1 or 20, we can print crit fail/success
            natural_roll = None 
            #If at advantage, take highest roll 
            if roll_mode == "Advantage (Highest)":
                kept_roll = max(rolls)
                dice_total = kept_roll
                mode_text = "Roll with Advantage: "

            #if at disadvantage, take lowest roll 
            elif roll_mode == "Disadvantage (Lowest)":
                kept_roll = min(rolls)
                dice_total = kept_roll
                mode_text = "Roll with Disadvantage: "

            #Else return just the sum of the rolls 
            else:
                dice_total = sum(rolls)
                mode_text = "Total roll: "
                if count == 1: 
                    natural_roll = rolls[0]


            # Check for critical success or failure
            crit_text = ""
            total_color = self.colors["total"]

            # if nat 20
            if sides == 20 and natural_roll == 20: 
                crit_text = "\nCritical Success!"

            # if nat 1 
            elif sides == 20 and natural_roll == 1:
                crit_text = "\nCritical Failure!"
                total_color = "#FF8A8A"
                
                
            # Add the ability modifier based on selection in GUI
            total_sum = dice_total + modifier

            # Format all dice results
            rolls_str = " + ".join(
                f"[{roll}]" for roll in rolls
            )

            # Format the modifier
            if ability_mod >= 0:
                modifier_str = f"+ {ability_mod}"
            else:
                modifier_str = f"- {abs(ability_mod)}"

            # Build the modifier text, adding proficiency only when checked
            modifier_text = modifier_str
            if prof != 0:
                modifier_text += f" + {prof}"

            # Show the results with formatting 
            self.individual_lbl.config(
                text=f"Character: {self.character_name}\n\n"
                     f"Roll Type: {roll_type}\n"
                     f"Rolls: {rolls_str}\n"
                     f"Modifier: {modifier_text}"
            )

        

            # Show the final total
            self.total_lbl.config(
                text=f"Final Total: {total_sum}{crit_text}",
                fg=total_color
            )

        # Handle any errors that may occur during the roll
        except (ValueError, KeyError):
            self.individual_lbl.config(
                text="Error reading dice or roll settings."
            )
            self.total_lbl.config(
                text="Final Total: -",
                fg=self.colors["total"]
            )


#Run it! 
if __name__ == "__main__":
    root = tk.Tk()
    app = DiceRollerApp(root)
    root.mainloop()
