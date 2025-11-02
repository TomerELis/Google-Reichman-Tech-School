import os
import sys

# Set this to True to debug in the GUI
RUN_IN_GUI = True
# ------------------------

def run_command(command, step_name):
    """Runs a shell command and exits if it fails."""
    print(f"\n--- INFO: Starting Step: {step_name} ---")
    print(f"Executing: {command}")
    
    # os.system runs the command in the shell
    return_code = os.system(command) 
    
    # Check if the command failed (return code is not 0)
    if return_code != 0:
        print(f"\n--- ERROR: Step '{step_name}' failed! ---")
        sys.exit(1) # Exit the script with an error

# ------------------------------------------------------------------
# CODE BELOW THIS LINE IS THE MAIN SCRIPT LOGIC (NOT PART OF THE FUNCTION)
# ------------------------------------------------------------------

# Step 1: Define the Compile Command
# This command runs compile.do.tcl and then quits
CMD_COMPILE = "vsim -c -do \"do compile.do.tcl; quit -f\""

# STEP 2 (ELABORATE) IS SKIPPED

# Step 3: Define the Simulate base on GUI (True or False)
if RUN_IN_GUI:  #True
    print("INFO: Building GUI command...")
    CMD_SIMULATE = (
        "vsim work.day5_tb " # Load un-optimized module
        "-sv_seed 1 "
        "-gui "              # Open the GUI
        "-do \"add wave -r /day5_tb/*; run 100ps\""  # Add waves and run
    )
else:           #False
    print("INFO: Building Batch command...")
    # FIX: Changed "run -all" to "run 100ps"
    CMD_SIMULATE = (
        "vsim -c work.day5_tb " # Load un-optimized module
        "-sv_seed 1 "
        "-logfile sim.log "     # Save the Transcript log
        "-wlf sim.wlf "         # Save the Waveform log
        "-do \"add wave -r /day5_tb/*; run 100ps; quit -f\"" # Add all waves, run, and exit
    )
    
    
# --- Main script execution ---
try:
    # 0. Clean up previous run files
    print("\n--- INFO: Cleaning up previous run files ---")
    
    # Removed "day5_opt" from the cleanup command
    os.system("del /f /q *.log *.wlf 2>nul & rd /s /q work 2>nul")

    # 1. Compile (vlib and vlog)
    run_command(CMD_COMPILE, "Compile")
    
    # 2. ELABORATE file IS REMOVED since it makes bugs (running the modelsim instead of questa sim)
    # ELABORATE happened in line 35 "vsim work.day5_tb"
    
    # 3. Simulate (vsim and run)
    run_command(CMD_SIMULATE, "Simulate")
    
    print("\n--- INFO: All steps completed successfully. ---")

except Exception as e:
    print(f"\n--- ERROR: An unexpected error occurred: {e} ---")
    sys.exit(1)