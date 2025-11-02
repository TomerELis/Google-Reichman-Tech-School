#creates a new library named work. This is where all compiled files go.
vlib work	

#compile
vlog -sv "day5.sv"
vlog -sv "day5_tb.sv"

#vsim day5_tb

#tells the simulator to immediately exit and close the program
