%calculate_FP_HEFA

%Ben Murdock, 12/1/25

%Calculate the flash point of HEFA using the documentation from SWRI/RR
%that includes a distillation test from ASTM D86. This data is correlated
%to test method D56 using ASTM D7215-16

close all
clear all
clc
%% Input Parameters

%All temperatures in C
T_IBP = 143.5;
T_5 = 155.1;
T_10 = 158.9;

%% Calculations

CFP = -55.5 + 0.164*T_IBP + 0.095*T_5 + 0.453 * T_10;

disp("Calculated flash point: " + string(CFP) + " C")
disp("Calculated flash point: " + string(convtemp(CFP,'C','K')) + " K")

%% Caluclated viscosity

T_desired = -40; %C

T_visc = [100,40]; %C

visc = [3.801,7.455]; %cSt

visc_desired = interp1(T_visc,visc,T_desired,'linear','extrap');

disp("Calculated viscosity: " + string(visc_desired) + " cSt")