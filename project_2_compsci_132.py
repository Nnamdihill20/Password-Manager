# -*- coding: utf-8 -*-
"""
File:    project_2_compsci_132.py
Authors: [Team Member 1], [Team Member 2], [Team Member 3]
Course:  CMPSC 132 - Project 2
Date:    [Date]

Simulated Election (SElection) 2024: Road Runner (RR) vs. Buggs Bunny (BB).
Reads county votes and state info, totals votes by state, awards
electoral votes, prints a summary chart, shows results up to a given
time, and plots county winners.

Run in Google Colab. Upload State-Info.csv and Voting-Counties.csv when asked.
"""

from google.colab import files
import os
from datetime import datetime
import matplotlib.pyplot as plt

# ===== Part 1: Classes and file reading - Author: [Team Member 1] =====

# Helper function to safely cast to integer
def safe_int(val, default=0):
  try:
    return int(float(val.strip()))
  except ValueError:
    return default

# Define the State and County classes first so they can be instantiated
class State:
  def __init__(self, values):
    self.state_id = values[1]
    self.values = values
    self.name = values[0]
    self.electoral_votes = safe_int(values[14])
    self.total_votes = 0
    self.rr_votes = 0
    self.bb_votes = 0
    self.num_counties = safe_int(values[12])
    self.counties_reported = 0

  def add_votes(self, county):
    self.total_votes += county.votes
    self.rr_votes += county.rr_votes
    self.bb_votes += county.bb_votes
    self.counties_reported += 1

  def winner(self):
    if self.rr_votes > self.bb_votes:
      return "RR"
    elif self.bb_votes > self.rr_votes:
      return "BB"
    return "Tie"

  def rr_percent(self):
    if self.total_votes == 0:
      return 0
    return self.rr_votes / self.total_votes * 100

  def bb_percent(self):
    if self.total_votes == 0:
      return 0
    return self.bb_votes / self.total_votes * 100

  def percent_complete(self):
    if self.num_counties == 0:
      return 0
    return self.counties_reported / self.num_counties * 100

  # Electoral votes won by RR
  def rr_electoral(self):
    if self.winner() == "RR":
      return self.electoral_votes
    return 0

  # Electoral votes won by BB
  def bb_electoral(self):
    if self.winner() == "BB":
      return self.electoral_votes
    return 0

  # Clears vote totals so they can be counted again
  def reset(self):
    self.total_votes = 0
    self.rr_votes = 0
    self.bb_votes = 0
    self.counties_reported = 0


class County:
  def __init__(self, values):
    self.values = values
    self.county = values[0]
    self.state_id = values[3]
    self.state_name = values[4]
    self.lat = float(values[6])
    self.lng = float(values[7])
    self.votes = safe_int(values[12])
    self.rr_votes = safe_int(values[13])
    self.bb_votes = safe_int(values[14])
    self.return_date = values[15]
    self.return_time = values[16]
    self.datetime = datetime.strptime(self.return_date + " " + self.return_time, "%m/%d/%Y %H:%M:%S")

# reads State-Info.csv into a dictionary of State objects
def read_state_file(filename):
  states = {}
  file = open(filename, "r")
  # skips the 2 title lines and the header
  file.readline()
  file.readline()
  file.readline()
  for line in file:
    if not line.strip():
      continue
    values = line.strip().split(",")
    # skips the United States total row (no state ID)
    if values[1] == "":
      continue
    state = State(values)
    states[state.state_id] = state
  file.close()
  return states

# Reads Voting-Counties.csv into a list of County objects
def read_county_file(filename):
  counties = []
  file = open(filename, "r")
  file.readline() # skips header
  for line in file:
    if not line.strip():
      continue
    values = line.strip().split(",")
    county = County(values)
    counties.append(county)
  file.close()
  return counties

# Adds each county's votes to its state
def summarize_votes(states, counties):
  for county in counties:
    if county.state_id in states:
      states[county.state_id].add_votes(county)

# Ask for uploads and run the logic
uploaded = files.upload()
print(os.listdir())
states = read_state_file("State-Info.csv")
counties = read_county_file("Voting-Counties.csv")
print(type(states))
print(type(counties))

"""Task 1 and 2: Sum votes by state and get percents"""
# Author: [Team Member 1]

summarize_votes(states, counties)

for state_id in states:
  s = states[state_id]
  print(f"{s.name}: Total {s.total_votes}, RR {s.rr_votes} ({s.rr_percent():.2f}%), BB {s.bb_votes} ({s.bb_percent():.2f}%)")

"""Task 3: Popular vote"""
# Author: [Team Member 2]

def popular_vote(states):
  rr_total = 0
  bb_total = 0
  for state_id in states:
    rr_total += states[state_id].rr_votes
    bb_total += states[state_id].bb_votes
  return rr_total, bb_total

rr_total, bb_total = popular_vote(states)
print()
print(f"Popular Vote - RR: {rr_total}  BB: {bb_total}")
if rr_total > bb_total:
  print("Road Runner wins the popular vote")
elif bb_total > rr_total:
  print("Buggs Bunny wins the popular vote")
else:
  print("The popular vote is a tie")

"""Task 4 and 5: Majority vote in each state gets the electoral votes"""
# Author: [Team Member 2]

def determine_popular_votes(states):
  for state_id in states:
    s = states[state_id]
    if s.winner() == "Tie":
      print(f"{state_id}: Tie, no electoral votes awarded")
    else:
      print(f"{state_id}: {s.winner()} wins {s.electoral_votes} electoral votes")

print()
determine_popular_votes(states)

"""Task 6: Electoral vote winner"""
# Author: [Team Member 2]

def electoral_vote(states):
  rr_ev = 0
  bb_ev = 0
  for state_id in states:
    rr_ev += states[state_id].rr_electoral()
    bb_ev += states[state_id].bb_electoral()
  return rr_ev, bb_ev

rr_ev, bb_ev = electoral_vote(states)
print()
print(f"Electoral Vote - RR: {rr_ev}  BB: {bb_ev}")
if rr_ev > bb_ev:
  print("Road Runner wins the election")
elif bb_ev > rr_ev:
  print("Buggs Bunny wins the election")
else:
  print("The electoral vote is a tie")

"""Task 7: Look up one state"""
# Author: [Team Member 2]

def state_summary(states, state_id):
  if state_id not in states:
    print("State ID not found")
    return
  s = states[state_id]
  print(f"State: {s.name} ({s.state_id})")
  print(f"Total Votes: {s.total_votes}")
  print(f"RR Votes: {s.rr_votes} ({s.rr_percent():.2f}%)")
  print(f"BB Votes: {s.bb_votes} ({s.bb_percent():.2f}%)")
  print(f"Counties Reported: {s.counties_reported} of {s.num_counties}")
  print(f"Winner: {s.winner()}")
  print(f"Electoral Votes: {s.electoral_votes}  (RR {s.rr_electoral()}, BB {s.bb_electoral()})")

print()
state_id = input("Enter a State ID (ex. PA): ").strip().upper()
state_summary(states, state_id)

"""Task 8: Summary chart"""
# Author: [Team Member 3]

def print_chart(states):
  print()
  print(f"{'State':<22}{'ID':<4}{'Votes':>10}{'RR Votes':>10}{'BB Votes':>10}{'Counties':>9}{'EV':>4}{'% In':>8}{'RR %':>8}{'BB %':>8}{'RR EV':>6}{'BB EV':>6}")
  for state_id in states:
    s = states[state_id]
    print(f"{s.name:<22}{s.state_id:<4}{s.total_votes:>10}{s.rr_votes:>10}{s.bb_votes:>10}{s.counties_reported:>9}{s.electoral_votes:>4}{s.percent_complete():>7.1f}%{s.rr_percent():>7.2f}%{s.bb_percent():>7.2f}%{s.rr_electoral():>6}{s.bb_electoral():>6}")
  rr_total, bb_total = popular_vote(states)
  rr_ev, bb_ev = electoral_vote(states)
  print(f"{'Grand Total':<26}{rr_total + bb_total:>10}{rr_total:>10}{bb_total:>10}{'':>45}{rr_ev:>6}{bb_ev:>6}")

print_chart(states)

"""Extra Credit 1 and 2: Plot county winners"""
# Author: [Team Member 3]

# Plots one dot per county, green for BB and magenta for RR
def plot_counties(counties, title):
  for county in counties:
    if county.bb_votes > county.rr_votes:
      color = "green"
    else:
      color = "magenta"
    plt.scatter(county.lng, county.lat, color=color, s=5)
  plt.title(title)
  plt.xlabel("Longitude")
  plt.ylabel("Latitude")
  plt.show()

# Extra Credit 1: all counties
plot_counties(counties, "County Winners (Green = BB, Magenta = RR)")

# Extra Credit 2: counties in the state entered for Task 7
state_counties = []
for county in counties:
  if county.state_id == state_id:
    state_counties.append(county)
if len(state_counties) > 0:
  plot_counties(state_counties, state_id + " County Winners (Green = BB, Magenta = RR)")

"""Task 9: Results up to a certain time"""
# Author: [Team Member 3]

def results_at_time(states, counties, when):
  # recount using only counties reported by that time
  for state_id in states:
    states[state_id].reset()
  for county in counties:
    if county.datetime <= when and county.state_id in states:
      states[county.state_id].add_votes(county)

  rr_total, bb_total = popular_vote(states)

  # only count electoral votes for states with all counties in
  rr_ev = 0
  bb_ev = 0
  for state_id in states:
    s = states[state_id]
    if s.counties_reported == s.num_counties:
      rr_ev += s.rr_electoral()
      bb_ev += s.bb_electoral()

  print()
  print(f"Results as of {when}")
  print(f"Popular Vote - RR: {rr_total}  BB: {bb_total}")
  if rr_total > bb_total:
    print("Road Runner is leading the popular vote")
  elif bb_total > rr_total:
    print("Buggs Bunny is leading the popular vote")
  else:
    print("The popular vote is tied")
  print(f"Electoral Vote - RR: {rr_ev}  BB: {bb_ev}")
  if rr_ev > bb_ev:
    print("Road Runner is leading the electoral vote")
  elif bb_ev > rr_ev:
    print("Buggs Bunny is leading the electoral vote")
  else:
    print("The electoral vote is tied")
  print()
  print(f"{'State':<22}{'% In':>8}{'RR %':>8}{'BB %':>8}  Leader")
  for state_id in states:
    s = states[state_id]
    print(f"{s.name:<22}{s.percent_complete():>7.1f}%{s.rr_percent():>7.2f}%{s.bb_percent():>7.2f}%  {s.winner()}")

print()
time_text = input("Enter a date and time (ex. 11/5/2024 22:00:00): ").strip()
try:
  when = datetime.strptime(time_text, "%m/%d/%Y %H:%M:%S")
  results_at_time(states, counties, when)
except ValueError:
  print("Invalid date/time format")
