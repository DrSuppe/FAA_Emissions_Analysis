%calculate_FAR

%Ben Murdock 11/11/25

%Calculate the stoich FAR for the 8/2/23 HEFA delivery organized by Rolls
%Royce. This is used in the FAA_LowFreqRedux to get an accurate equivalence
%ratio. 

close all
clear all
clc
%% Input Parameters
m_percent_H = 0.1536;
m_percent_C = 0.8464; 

mass_percent = [m_percent_H,m_percent_C];

HEFA_2DGCfile = "HEFA_2DGC.csv";

%% Constants
MW_H = 1.0078; %g/mol
MW_C = 12.011; %g/mol
MW = [MW_H, MW_C];

MW_air = 28.96; %g/mol

%% Calculations

%Convert the mass percentages to mole percentages
moles = mass_percent./MW;

mole_frac = moles./sum(moles);

%Calculate the H/C ratio

HC_ratio = mole_frac(1)/mole_frac(2);
disp("H/C ratio is: " + HC_ratio)

%Calculate the stoich coefficient a_stoich

a_stoich = mole_frac(1)/4 + mole_frac(2); %This is the number of moles of air needed to react with 1 mole of fuel

%Convert back to a mass basis

mass_air = a_stoich*MW_air; %g

masses_fuel = moles.*MW;
mass_fuel = sum(masses_fuel);

%Calculate the fuel/air ratio on a mass basis

FAR = sum(mass_percent)./mass_air;

disp("FAR is: " + FAR)

%% Calculate total molecular weight

MW_perC = sum(mole_frac.*MW); %per Carbon
disp("Total MW is: " + MW_perC + " per carbon atom")

%% Read the table

A = readtable(HEFA_2DGCfile);

%Calculate C number

C_number = nansum(A.C_number.*A.Percent/100);
disp("C number is: " + C_number)


% Total MW

H_number = C_number*HC_ratio;

MW_total = MW_C*C_number + MW_H*H_number;

% MW_total = MW_perC*C_number;

disp("Total MW is: " + MW_total)