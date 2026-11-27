import csv
import math
import statistics
import matplotlib.pyplot as plt
import sys
def load_data(f_file):
    with open (f_file) as file:
        reader=csv.DictReader(file)
        rows=[]
        for row in reader:
            rows.append(row)
    return rows        
       
def get_numeric_data(rows,column):
    invalid_count=0
    num=[]
    for row in rows:
        try:
          k=float(row[column])
          if math.isfinite(k):
           num.append(k)
          else:
             invalid_count+=1 
        except (ValueError,TypeError):
         invalid_count+=1
    return num,invalid_count
def calculate_statistics(data):
   if not  data:
      raise ValueError("Data cannot be empty")
   for i in range(len(data)):
      if isinstance(data[i],bool) or not isinstance(data[i],(int,float)) or not math.isfinite(data[i]):
         raise ValueError
   mean=statistics.mean(data)
   median=statistics.median(data)
   v=0
   for i in range(len(data)):
    v=(data[i]-mean)*(data[i]-mean) + v
   variance=v/len(data)  
   standard_deviation=math.sqrt(variance)
   maximum=max(data)
   minimum=min(data)
   data_range=maximum-minimum
   return mean,median,variance,standard_deviation,maximum,minimum,data_range
def calculate_correlation(x, y):   
   l3,l2,l=0,0,0
   if not x or not y  or  not len(y)==len(x) or not all(isinstance(i_1,(int,float)) and  not isinstance(i_1, bool) for i_1 in x) or not all(isinstance(i_2,(int,float))and not isinstance(i_2, bool) for i_2 in y) or not all(math.isfinite(i_1) for i_1 in x) or not all(math.isfinite(i_2) for i_2 in y ):
     raise ValueError("invalid input") 
   x_mean=statistics.mean(x)
   y_mean=statistics.mean(y) 
   if  len(set(x))==1 or len(set(y))==1:
        raise ValueError("Correlation undefined: constant column")
   for i in range(len(x)):
       l=(x[i]-x_mean)*(y[i]-y_mean)+l
       l2=((x[i]-x_mean)*(x[i]-x_mean))+l2
       l3=((y[i]-y_mean)*(y[i]-y_mean))+l3
   r=l/math.sqrt(l2*l3)    
   return r
def linear_regression(x,y):
   l=l2=0
   if not x or not y  or   len(y)!=len(x) or not all(isinstance(k_1,(int,float))for k_1 in x) or not all(isinstance(k_2,(int,float))for k_2 in y) or  any(isinstance(k_3,bool) for k_3 in x ) or any(isinstance(k_4,bool) for k_4 in y ) or not all(math.isfinite(k_5) for k_5 in y) or not all(math.isfinite(k_6) for k_6 in x):
      raise ValueError("invalid input")
   x_mean=statistics.mean(x)
   y_mean=statistics.mean(y) 
   if len(set(x))==1:
      raise ValueError
   for i in range(len(x)):
      l=(x[i]-x_mean)*(y[i]-y_mean)+l
      l2=((x[i]-x_mean)*(x[i]-x_mean))+l2
   b=l/l2  
   a=y_mean-b*x_mean
   return a,b
def plot_histogram(data):
   plt.hist(data,bins=5,edgecolor="black",linewidth=1.5)
   plt.xlabel("Values")
   plt.ylabel("Frequency")
   plt.title("Data Distribution")
   plt.show()
def plot_scatter(x, y):
   plt.scatter(x,y)
   plt.xlabel("X Values")
   plt.ylabel("Y Values")
   plt.title("Scatter Plot")
   plt.show()
def plot_regression(x, y):
   a,b=linear_regression(x,y)
   y_pred=[]
   for i in range(len(x)):
         y_pred.append(a+b*x[i])
   plt.scatter(x,y)
   plt.plot(x,y_pred,label="Regression Line")
   plt.legend()
   plt.xlabel("X Values")
   plt.ylabel("Y Values")
   plt.title("Regression Plot")
   plt.show()
 
def main():
 rows = None
 num = None
 while True: 
   print("===== DATA ANALYSIS TOOL =====")
   print("1. Load CSV File")
   print("2. Calculate Statistics")
   print("3. Calculate Correlation")
   print("4. Linear Regression")
   print("5. Plot Histogram")
   print("6. Plot Scatter")
   print("7. Plot Regression")
   print("0. Exit")
   choice=input("Choose an option: ")

   match choice:
    case "0":
         sys.exit("Good Bye")  
    case "1":
      try: 
       rows=None
       num=None
       print("Load CSV File")
       file_name=input("Enter file name: ")
       rows=load_data(file_name)
       if not rows:
         print("CSV file is empty")
         continue
       column=list(rows[0].keys())
       for i in column:
         print(i)
       cl=input("Choose a column: ")  
       num,invalid_count=get_numeric_data(rows, cl) 
       print("valid",num)
       if invalid_count!=0:
         print("invalid",invalid_count)
      except FileNotFoundError:
       print("File does not exist")
      except KeyError:
        print("Column does not exist")  
    case "2":
         if rows is None or num is None:
            print("Please Add file CSV")
            continue
         print("calculate statistics")
         mean,median,variance,standard_deviation,maximum,minimum,data_range=calculate_statistics(num)
         print("Mean",mean)
         print("Median",median)
         print("Variance",variance)
         print("Standard Deviation",standard_deviation)
         print("Maximum",maximum)    
         print("Minimum",minimum)
         print("Data Range",data_range)
    case "3":
      if rows is None: 
       print("Please Add file CSV")
       continue
      try: 
         print("calculate correlation")
         cl1=input("Give Me Column: ")     
         cl2=input("Give Me The Sec Column: ")
         num_1,invalid_count_1=get_numeric_data(rows, cl1)
         num_2,invalid_count_2=get_numeric_data(rows, cl2)
         if invalid_count_1!=0 or invalid_count_2 !=0:
            print("invalid_1",invalid_count_1)
            print("invalid_2",invalid_count_2)
            continue
         r=calculate_correlation(num_1,num_2)
         print(f"Correlation Coefficient: {r:.2f}")
      except ValueError as e:  
         print(e)
      except KeyError:
              print("Column does not exist")     
    case "4":
         print("calculate regrssion")
         if rows is None: 
            print("Please Add file CSV")
            continue
         try: 
            print("Calculate Linear Regression")
            cl3=input("Give Me Column: ")     
            cl4=input("Give Me The Sec Column: ")
            num_3,invalid_count_3=get_numeric_data(rows, cl3)
            num_4,invalid_count_4=get_numeric_data(rows, cl4)
            if invalid_count_3!=0 or invalid_count_4 !=0:
              print("invalid_1",invalid_count_3)
              print("invalid_2",invalid_count_4)
              continue
            a,b=linear_regression(num_3,num_4)
            print(f"Linear Regression Coefficient: Y={a:.2f}+{b:.2f}X ")
         except ValueError as er:
            print(er)
         except KeyError:
                 print("Column does not exist")       
    case "5":
         print("Plot Histogram")   
         if rows is None: 
            print("Please Add file CSV")
            continue
         try: 
            cl5=input("Give Me Column: ")     
            num_5,invalid_count_5=get_numeric_data(rows, cl5)
            if invalid_count_5!=0 or num_5==[]:
              print("invalid_1",invalid_count_5)
              continue 
            plot_histogram(num_5)
         except ValueError as err:
            print(err)  
         except KeyError:
                 print("Column does not exist")      
    case "6":
         print("Plot Scatter")       
         if rows is None: 
            print("Please Add file CSV")
            continue
         try: 
            cl7=input("Give Me Column: ")     
            cl8=input("Give Me The Sec Column: ")
            num_7,invalid_count_7=get_numeric_data(rows, cl7)
            num_8,invalid_count_8=get_numeric_data(rows, cl8)
            if invalid_count_7!=0 or invalid_count_8 !=0 or num_7==[] or num_8==[] or len(num_8)!=len(num_7):
              print("invalid_1",invalid_count_7)
              print("invalid_2",invalid_count_8)
              continue
            plot_scatter(num_7,num_8)
         except ValueError as er_1:
            print(er_1)
         except KeyError:
                 print("Column does not exist")     
    case "7":
         print("Plot Regression")       
         if rows is None: 
            print("Please Add file CSV")
            continue
         try: 
            cl9=input("Give Me Column:")     
            cl10=input("Give Me The Sec Column:")
            num_9,invalid_count_9=get_numeric_data(rows, cl9)
            num_10,invalid_count_10=get_numeric_data(rows, cl10)
            if invalid_count_9!=0 or invalid_count_10 !=0 or num_9==[] or num_10==[] or len(num_9)!=len(num_10):
              print("invalid_1",invalid_count_9)
              print("invalid_2",invalid_count_10)
              continue
            plot_regression(num_9,num_10)
         except ValueError as er_2:
            print(er_2)    
         except KeyError:
                 print("Column does not exist")      
    case _:
         print("Please Choose Between 0 And 7")            
if __name__ == "__main__":
 main()     
