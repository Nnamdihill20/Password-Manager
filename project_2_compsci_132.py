# -*- coding: utf-8 -*-
"""
File:    project_2_compsci_132.py
Authors: Jamir Watkins, Lauren

Simulated Election (SElection) 2024: Road Runner (RR) vs. Buggs Bunny (BB).
Reads county votes and state info, totals votes by state, awards
electoral votes, prints a summary chart, shows results up to a given
time, and plots county winners.
"""

from datetime import datetime
import matplotlib.pyplot as plt

#Part 1: Classes and file reading

class State:
  def __init__(self, values):
    self.name = values[0]
    self.state_id = values[1]
    self.num_counties = int(values[12])
    self.electoral_votes = int(values[14])
    self.reset()

  #Sets vote totals to 0
  def reset(self):
    self.total_votes = 0
    self.rr_votes = 0
    self.bb_votes = 0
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

  #Percent of the state's votes for one candidate
  def percent(self, votes):
    if self.total_votes == 0:
      return 0
    return votes / self.total_votes * 100

  def percent_complete(self):
    return self.counties_reported / self.num_counties * 100

  #Electoral votes won by a candidate ("RR" or "BB")
  def electoral(self, candidate):
    if self.winner() == candidate:
      return self.electoral_votes
    return 0


class County:
  def __init__(self, values):
    self.state_id = values[3]
    self.lat = float(values[6])
    self.lng = float(values[7])
    self.votes = int(values[12])
    self.rr_votes = int(values[13])
    self.bb_votes = int(values[14])
    self.datetime = datetime.strptime(values[15] + " " + values[16], "%m/%d/%Y %H:%M:%S")

#Reads State-Info.csv into a dictionary of State objects
def read_state_file(filename):
  states = {}
  file = open(filename, "r")
  #skips the 2 title lines and the header
  file.readline()
  file.readline()
  file.readline()
  for line in file:
    values = line.strip().split(",")
    #skips blank lines and the United States row (no state ID)
    if len(values) < 15 or values[1] == "":
      continue
    states[values[1]] = State(values)
  file.close()
  return states

#Reads Voting-Counties.csv into a list of County objects
def read_county_file(filename):
  counties = []
  file = open(filename, "r")
  file.readline() #skips header
  for line in file:
    if line.strip():
      counties.append(County(line.strip().split(",")))
  file.close()
  return counties

#Adds each county's votes to its state
def summarize_votes(states, counties):
  for county in counties:
    states[county.state_id].add_votes(county)

#Returns the name of whoever has more votes
def leader(rr, bb):
  if rr > bb:
    return "Road Runner"
  elif bb > rr:
    return "Buggs Bunny"
  return "Tie"

#In Colab, ask for the file uploads. On a computer, the CSV files
#just need to be in the same folder as this .py file.
try:
  from google.colab import files
  files.upload()
except ImportError:
  pass

states = read_state_file("State-Info.csv")
counties = read_county_file("Voting-Counties.csv")

"""Task 1 and 2: Sum votes by state and get percents"""
#Authors: Jamir Watkins, Lauren

summarize_votes(states, counties)

for s in states.values():
  print(f"{s.name}: Total {s.total_votes}, RR {s.rr_votes} ({s.percent(s.rr_votes):.2f}%), BB {s.bb_votes} ({s.percent(s.bb_votes):.2f}%)")

"""Task 3: Popular vote"""
#Authors: Jamir Watkins, Lauren

def popular_vote(states):
  rr_total = 0
  bb_total = 0
  for s in states.values():
    rr_total += s.rr_votes
    bb_total += s.bb_votes
  return rr_total, bb_total

rr_total, bb_total = popular_vote(states)
print()
print(f"Popular Vote - RR: {rr_total}  BB: {bb_total}")
print("Popular vote winner:", leader(rr_total, bb_total))

"""Task 4 and 5: Majority vote in each state gets the electoral votes"""
#Authors: Jamir Watkins, Lauren

print()
for s in states.values():
  if s.winner() == "Tie":
    print(f"{s.state_id}: Tie, no electoral votes awarded")
  else:
    print(f"{s.state_id}: {s.winner()} wins {s.electoral_votes} electoral votes")

"""Task 6: Electoral vote winner"""
#Authors: Jamir Watkins, Lauren

#only_complete=True counts just the states with all counties reported (Task 9)
def electoral_vote(states, only_complete=False):
  rr_ev = 0
  bb_ev = 0
  for s in states.values():
    if only_complete and s.counties_reported < s.num_counties:
      continue
    rr_ev += s.electoral("RR")
    bb_ev += s.electoral("BB")
  return rr_ev, bb_ev

rr_ev, bb_ev = electoral_vote(states)
print()
print(f"Electoral Vote - RR: {rr_ev}  BB: {bb_ev}")
print("Election winner:", leader(rr_ev, bb_ev))

"""Task 7: Look up one state"""
#Authors: Jamir Watkins, Lauren

def state_summary(states, state_id):
  if state_id not in states:
    print("State ID not found")
    return
  s = states[state_id]
  print(f"State: {s.name} ({s.state_id})")
  print(f"Total Votes: {s.total_votes}")
  print(f"RR Votes: {s.rr_votes} ({s.percent(s.rr_votes):.2f}%)")
  print(f"BB Votes: {s.bb_votes} ({s.percent(s.bb_votes):.2f}%)")
  print(f"Counties Reported: {s.counties_reported} of {s.num_counties}")
  print(f"Winner: {s.winner()}")
  print(f"Electoral Votes: {s.electoral_votes}  (RR {s.electoral('RR')}, BB {s.electoral('BB')})")

print()
state_id = input("Enter a State ID (ex. PA): ").strip().upper()
state_summary(states, state_id)

"""Task 8: Summary chart"""
#Authors: Jamir Watkins, Lauren

def print_chart(states):
  print()
  print(f"{'State':<22}{'ID':<4}{'Votes':>10}{'RR Votes':>10}{'BB Votes':>10}{'Counties':>9}{'EV':>4}{'% In':>8}{'RR %':>8}{'BB %':>8}{'RR EV':>6}{'BB EV':>6}")
  for s in states.values():
    print(f"{s.name:<22}{s.state_id:<4}{s.total_votes:>10}{s.rr_votes:>10}{s.bb_votes:>10}{s.counties_reported:>9}{s.electoral_votes:>4}{s.percent_complete():>7.1f}%{s.percent(s.rr_votes):>7.2f}%{s.percent(s.bb_votes):>7.2f}%{s.electoral('RR'):>6}{s.electoral('BB'):>6}")
  rr_total, bb_total = popular_vote(states)
  rr_ev, bb_ev = electoral_vote(states)
  print(f"{'Grand Total':<26}{rr_total + bb_total:>10}{rr_total:>10}{bb_total:>10}{'':>45}{rr_ev:>6}{bb_ev:>6}")

print_chart(states)

"""Extra Credit 1 and 2: Plot county winners"""
#Authors: Jamir Watkins, Lauren

#Plots one dot per county, green for BB and magenta for RR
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

#all counties
plot_counties(counties, "County Winners (Green = BB, Magenta = RR)")

#counties in the state entered for Task 7
state_counties = [c for c in counties if c.state_id == state_id]
if state_counties:
  plot_counties(state_counties, state_id + " County Winners (Green = BB, Magenta = RR)")

"""Task 9: Results up to a certain time"""
#Authors: Jamir Watkins, Lauren

def results_at_time(states, counties, when):
  #recount using only counties reported by that time
  for s in states.values():
    s.reset()
  summarize_votes(states, [c for c in counties if c.datetime <= when])

  rr_total, bb_total = popular_vote(states)
  rr_ev, bb_ev = electoral_vote(states, only_complete=True)

  print()
  print(f"Results as of {when}")
  print(f"Popular Vote - RR: {rr_total}  BB: {bb_total}")
  print("Leading the popular vote:", leader(rr_total, bb_total))
  print(f"Electoral Vote - RR: {rr_ev}  BB: {bb_ev}")
  print("Leading the electoral vote:", leader(rr_ev, bb_ev))
  print()
  print(f"{'State':<22}{'% In':>8}{'RR %':>8}{'BB %':>8}  Leader")
  for s in states.values():
    print(f"{s.name:<22}{s.percent_complete():>7.1f}%{s.percent(s.rr_votes):>7.2f}%{s.percent(s.bb_votes):>7.2f}%  {s.winner()}")

print()
time_text = input("Enter a date and time (ex. 11/5/2024 22:00:00): ").strip()
try:
  when = datetime.strptime(time_text, "%m/%d/%Y %H:%M:%S")
  results_at_time(states, counties, when)
except ValueError:
  print("Invalid date/time format")
