# Open csv file 
# read each row of the file separated by ,
# create row by column matrix
# Set each entry of the matrix as the weight between two edges 
    # (x, x) and unspecified edges = 0 
# print filled matrix 


# Example input:
# 0, 3, 50
# 3, 0, 45
# 0, 0, 30
# 3, 3, 23

# Example output:
# 30 0 0  45
# 0  0 0  0
# 0  0 0  0
# 50 0 0  23

import csv
import numpy as np

#from tube_planning.networks.network import Network
from pathlib import Path
import csv 
import numpy as np 

# Constructs a proposal instance (containing: name, adj_mat, edge_table) using information provided by the csv file
def from_file(csv_file, weights_are_travel_times=True, name=None):
    if not name:
        default_name = str(Path(csv_file))
    else: 
        default_name = name
    with open(csv_file) as f:
        line_reader = csv.reader(f, delimiter=',')
        total_max = []
        list_of_rows = []
        for row in line_reader:
            int_row = [int(x) for x in row]
            if int_row[0] < 0 or int_row[1] < 0:
                raise ValueError('Stations are only represented by non-negative numbers')
            if int_row[1] == int_row[0] or int_row[0] == int_row[1]:
                if int_row[2] != 0: 
                    raise ValueError('Cannot have a negative connection or non-zero connections between stations')
            if int_row[2] < 0:
                raise ValueError('Cannot have a negative connection or non-zero connections between stationss')
            list_of_rows.append(int_row)
            max_of_row = max(int_row[0], int_row[1])
            total_max.append(max_of_row)
        matrix_dimension = max(total_max)
        matrix = np.zeros((matrix_dimension+1, matrix_dimension+1), dtype=float) # make matrix of max input dimensions
        for edge in list_of_rows:
            if weights_are_travel_times:
                if edge[2] == 0:
                    continue
                trains_per_hour = 60/edge[2]
                matrix[edge[1]][edge[0]] = trains_per_hour
                matrix[edge[0]][edge[1]] = trains_per_hour
                edge[2] = trains_per_hour
            else:
                matrix[edge[1]][edge[0]] = edge[2]
                matrix[edge[0]][edge[1]] = edge[2]
    return (default_name, matrix, list_of_rows)

    # def __init__(self, name: str, *, adj_mat, edge_table):
    #     """Checks that proposal names are new and creates a new Proposal Instance"""
    #     name_str = str(name)
    #     if name_str in Proposal.names_in_use:
    #         raise TypeError(f'{name_str} already in use, please use another one')
    #     self.name = name_str 
    #     Proposal._all_proposals.append(self.name)
    #     super().__init__(adj_mat=adj_mat, edge_table=edge_table)

    # def __str__(self):
    #     """Display information (e.g. via ``print``) for ``Proposal``s.

    #     THIS METHOD IS PROVIDED TO YOU, AND DOES NOT NEED TO BE TESTED IN YOUR TEST SUITE.
    #     """
    #     return super().__str__().replace("Network", f"Proposal ({self.name})")
    #

#print(from_file('myweightNegWeight.txt', weights_are_travel_times=False)[1])
