# Learning loop

#while loop
#for loop

#let's
# Rajiv=10
# while Rajiv>5:
#     print('Aako aakai')
#     Rajiv -=1
import tkinter as tk
from tkinter import ttk
import random

class SensorControlApp:
    def __init__(self, root):  # Fixed constructor
        self.root = root
        self.root.title("Smart Environment Controller")
        self.root.configure(bg='#2E2E2E')
        
        # Configure styles
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        # Custom style configurations
        self.style.configure('TFrame', background='#2E2E2E')
        self.style.configure('TLabel', background='#2E2E2E', foreground='white', font=('Helvetica', 12))
        self.style.configure('TLabelframe', background='#2E2E2E', foreground='white', 
                           font=('Helvetica', 14, 'bold'), relief='raised', borderwidth=2)
        self.style.configure('TLabelframe.Label', background='#2E2E2E', foreground='#00FFAA')
        self.style.configure('Horizontal.TScale', background='#2E2E2E', troughcolor='#404040',
                           slidercolor='#00FFAA', bordercolor='#2E2E2E', 
                           darkcolor='#2E2E2E', lightcolor='#2E2E2E')
        
        # Create main container
        self.main_frame = ttk.Frame(root, padding=20)
        self.main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Sensor Data Section
        self.sensor_frame = ttk.LabelFrame(self.main_frame, text=" ENVIRONMENT DATA ", padding=20)
        self.sensor_frame.grid(row=0, column=0, padx=10, pady=10, sticky=tk.W)
        
        # Temperature Display
        self.temp_label = ttk.Label(self.sensor_frame, 
                                  text="25°C\nTemperature",
                                  font=('Helvetica', 24, 'bold'),
                                  foreground='#00FFAA',
                                  justify='center')
        self.temp_label.grid(row=0, column=0, padx=20, pady=10)
        
        # Humidity Display
        self.humidity_label = ttk.Label(self.sensor_frame, 
                                      text="60%\nHumidity",
                                      font=('Helvetica', 24, 'bold'),
                                      foreground='#00FFFF',
                                      justify='center')
        self.humidity_label.grid(row=0, column=1, padx=20, pady=10)
        
        # Motor Control Section
        self.motor_frame = ttk.LabelFrame(self.main_frame, text=" MOTOR CONTROL ", padding=20)
        self.motor_frame.grid(row=1, column=0, padx=10, pady=10, sticky=tk.W)
        
        # Speed Display
        self.speed_label = ttk.Label(self.motor_frame, 
                                   text="0% SPEED",
                                   font=('Helvetica', 18, 'bold'),
                                   foreground='#FFAA00')
        self.speed_label.grid(row=0, column=0, columnspan=2, pady=10)
        
        # Modern Slider
        self.speed_slider = ttk.Scale(self.motor_frame, 
                                    from_=0, 
                                    to=100, 
                                    orient=tk.HORIZONTAL,
                                    style='Horizontal.TScale',
                                    command=self.update_speed)
        self.speed_slider.grid(row=1, column=0, padx=20, pady=15, ipadx=50)
        
        # Emergency Stop Button
        self.stop_btn = tk.Button(self.motor_frame,
                                text="EMERGENCY STOP",
                                font=('Helvetica', 12, 'bold'),
                                bg='#FF0000',
                                fg='white',
                                activebackground='#CC0000',
                                activeforeground='white',
                                relief='raised',
                                borderwidth=3)
        self.stop_btn.grid(row=1, column=1, padx=20, pady=10)
        
        # Update sensor data periodically
        self.update_sensor_data()
        
    def update_sensor_data(self):
        # Simulate sensor data with modern look
        temp = random.randint(20, 35)
        humidity = random.randint(40, 80)
        
        self.temp_label.config(text=f"{temp}°C\nTemperature")
        self.humidity_label.config(text=f"{humidity}%\nHumidity")
        
        # Schedule next update after 2 seconds
        self.root.after(2000, self.update_sensor_data)
    
    def update_speed(self, value):
        speed = int(float(value))
        self.speed_label.config(text=f"{speed}% SPEED")
        # Add color change based on speed
        if speed > 75:
            self.speed_label.config(foreground='#FF5555')
        elif speed > 40:
            self.speed_label.config(foreground='#FFAA00')
        else:
            self.speed_label.config(foreground='#00FF00')

if __name__ == "__main__":  # Fixed main check
    root = tk.Tk()
    app = SensorControlApp(root)
    root.mainloop()
