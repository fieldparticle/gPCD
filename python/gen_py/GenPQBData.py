from gen_py.utilities import *
import random
#from gen_py.GenDataBase import *
from gen_py.pdata import *
import time
from BinaryFileUtilities import *
class GenPQBData():

    select_list = []
    flg_stop = False
    do_max_scale = False
    name = "GenPQBData"
    def __init__(self):
        super().__init__()

    #******************************************************************
    # Standrd create
    #
    def create(self,parent,itemcfg):
        self.parent = parent
        self.bobj = parent.bobj
        self.cfg = self.bobj.cfg.config
        self.log = self.bobj.log
        self.itemcfg = itemcfg

    def openSelectionsFile(self):
    # Create the data directory if it does not exist
        try:
            if not os.path.exists(self.itemcfg.data_dir):
                os.makedirs(self.itemcfg.data_dir)
        except BaseException as e1:
            self.log.log(self,f"Error creating data directory:{self.itemcfg.data_dir}, err: {e1}")
            return
        # Open the selections file
        self.clear_selections()
        try :
            self.open_selections_file()
        except BaseException as e2:
            self.log.log(self,f"Error opening:{self.itemcfg.selections_file}, err: {e2}")
            return

    #******************************************************************
    # load all lines from the particle selections file into selections list
    # 
    #
    def open_selections_file(self):
        with open(self.itemcfg.selections_file,"r",newline='') as csvfl:
            reader = csv.DictReader(csvfl, delimiter=',',dialect='excel')
            for row in reader:
                if row["sel"] == 's':
                    self.select_list.append(row)
        return    

    def clear_files(self):
        clear_files(self.itemcfg)   
    #******************************************************************
    # Clear selections file list
    # 
    #
    def clear_selections(self):
        self.select_list.clear() 

    def gen_data(self):
        self.openSelectionsFile()
        clear_files(self.itemcfg)
        self.do_all_files_dbg()

    
    def gen_random_numbers_in_range(self,low, high, n):
        return random.sample(range(low, high), n)
  
    def calculate_test_properties(self):
        try :
           #print(self.index)
            self.collision_density      = float(self.select_list[self.index]["cdens"])
            self.number_particles       = int(self.select_list[self.index]["tot"])
            self.radius                 = float(self.select_list[self.index]["radius"])
            self.sepdist                = float(self.itemcfg.particle_separation)
        except BaseException as e:
            
            raise BaseException(f"calculate_test_properties Key error in record:{e}")
        # get diameter
        D = (2.0*self.radius)
        # how many particle fit in the 1.0 square cell
        subcell = math.floor(1.0/D)
        # how long is this numebr of particles
        len_parts = subcell*D

        # if the len is greater than 1.0 then remove particles unit there is some space left
        while len_parts >= 0.99:
            len_parts -= D

        # What is the maximum number of particle that can fit
        self.particles_in_row = round(len_parts/D)

        subcell = 1.0/self.particles_in_row
        dist =(subcell-2.0*self.radius) 
        self.sepdist = dist/2.0

        self.center_line_length     = 2.0*self.sepdist+2.0*self.radius

        self.particles_in_row       = int(math.floor(1.00 /self.center_line_length))
        self.particles_in_col       = int(math.floor(1.00 /self.center_line_length))
        self.particles_in_layers    = int(math.floor(1.00 /self.center_line_length))
        self.particles_in_cell      = int(self.particles_in_row*self.particles_in_col*self.particles_in_layers)
        if self.itemcfg.cell_array_size == 0:
            self.cell_occupancy_list_size   = self.particles_in_cell+10
        else:
            self.cell_occupancy_list_size = self.itemcfg.cell_array_size
        self.tot_num_cells              = int(self.number_particles / self.particles_in_cell)
        self.num_collisions_per_cell    = int(self.particles_in_cell*self.collision_density)
        
        # Can't have odd number of particles in collsions 
        # Calculations here are based on particles in collsion not particle pairs
       # if self.num_collisions_per_cell % 2 != 0:
        #    self.num_collisions_per_cell+=1
       
        self.tot_num_collsions          = self.num_collisions_per_cell*self.tot_num_cells 
        self.side_length                = self.calc_side_length(self.number_particles,self.particles_in_cell)+1
        self.side_length_count          = self.side_length+1
        self.cell_x_len                 = self.side_length
        self.cell_y_len                 = self.side_length
        self.cell_z_len                 = self.side_length
      
        self.set_file_name = "{:03d}CollisionDataSet{:d}X{:d}X{:d}".format(self.index,self.number_particles,self.tot_num_collsions,self.side_length)
        self.test_file_name = self.itemcfg.data_dir + '/' + self.set_file_name + '.tst'
        self.test_bin_name = self.itemcfg.data_dir + '/' + self.set_file_name + '.bin'
        if os.path.exists(self.test_bin_name) and self.itemcfg.replace_all == False:
            print(f"File {self.test_bin_name} won't be replaced.")
            return 1
        
        self.report_file = self.itemcfg.data_dir + '/' + self.set_file_name 

        self.log.log(self,f"Collsion Density: { self.collision_density},Number particles:{self.number_particles},Radius: {self.radius}, Separation Dist: {self.sepdist:.4f}, Center line length: {self.center_line_length:.2f}")
        self.log.log(self,f"Particles in row: {self.particles_in_row}, Particles in Column: {self.particles_in_col}, Particles per cell: {self.particles_in_cell}")
        self.log.log(self,f"Cell array size: {self.cell_occupancy_list_size }")
        return 0


    #******************************************************************
    # Write the tst files taht are read by particle.exe for tests
    # 
    #
    def place_particles(self,xx,yy,zz,row,col,layer,w_list):

        
        # If particle cont is greater than the required numbe of particles return 3 to end the
        if (self.particle_count >= self.number_particles):
            return 3

        # IF number collsions met return 2
        if(self.particles_in_cell_count > self.particles_in_cell ):
            return 2
        
        # Switch for the range function
        if(self.do_max_scale == True):
            self.do_max_scale = False
        else:
            self.do_max_scale = True


        particle_struct = pdata()
        #print(f"particle: {self.particle_count}, xx={xx}, yy= {yy}, zz={zz}, layer= {layer}, row= {row} col= {col}")
        #                         |offset so no particle is in a cell with a zero in it|
       
        subcell = 1.0/self.particles_in_row
        dist =(subcell-2.0*self.radius) 
        sep = dist/2.0

        self.center_line_length     = 2.0*sep+2.0*self.radius
        self.switch_col = False
        odd_colum = 0
        if col == 0:
            odd_colum = 0
            self.switch_col = False
        else:
            odd_column = col%2
            self.switch_col  = True

        # If more colsions are needed
        if(self.collsions_in_cell_count < self.num_collisions_per_cell):
            if col%2:
                rx = 0.5 + sep + 0.25*self.radius + self.center_line_length*col+xx
                self.collsions_in_cell_count+=1
                self.collision_count+=1
                particle_struct.ptype = 0
                self.switch_col = False
            else:
                rx = 0.5 + sep + self.radius + self.center_line_length*col+xx
                self.collsions_in_cell_count+=1
                self.collision_count+=1
                particle_struct.ptype = 0
                self.switch_col = True
        else:
            particle_struct.ptype = 0
            rx = 0.5 + sep + self.radius + self.center_line_length*col+xx


        ry = 0.5 + sep + self.radius + self.center_line_length*row+yy        
        rz = 0.5 + sep + self.radius + self.center_line_length*layer+zz
    
        if round(rx) == 1 and round(ry) == 1 and round(rz) == 1:
            self.collsion_count_check = self.collsions_in_cell_count
        


        #print(f"row{row}:col{col} <{rx},{ry},{rz}> Cell:<{round(rx)},{round(ry)},{round(rz)}>")
        if self.itemcfg.particle_enumeration == 'random':
            particle_struct.pnum = self.rand_data[self.particle_count]

        elif self.itemcfg.particle_enumeration == 'scale':
            if self.do_max_scale == True:
                self.last_max_scale-=1
                particle_struct.pnum = self.last_max_scale
            else:
                self.last_min_scale+=1
                particle_struct.pnum = self.last_min_scale
            
        elif self.itemcfg.particle_enumeration == 'sequential':    
            particle_struct.pnum = self.particle_count + 1    

        particle_struct.rx = rx
        particle_struct.ry = ry
        particle_struct.rz = rz
        if (rx < 0.5 or ry < 0.5 or rz < 0.5):
            print(f"Error: Particle {particle_struct.pnum} at <{rx},{ry},{rz}> is out of bounds for side length {self.side_length}")
            return 4
        if (
            test_ArrayToIndex(
                rx,
                ry,
                rz,
                self.cell_x_len,
                self.cell_y_len,
                self.cell_z_len,
            )
            == -1
        ):
            print(f"Error: Particle {particle_struct.pnum} at <{rx},{ry},{rz}> is out of bounds for side length {self.side_length}")
            return 4
        particle_struct.radius = self.radius
        w_list.append(particle_struct)
        self.particle_count+=1
        self.particles_in_cell_count +=1

        if self.old_rx < rx:
            self.old_rx = rx
        if self.old_ry < ry:
            self.old_ry = ry
        if self.old_rz < rz:
            self.old_rz = rz
        self.max_cell_location = [round(self.old_rx),round(self.old_ry),round(self.old_rz)]
        return 0
    
    def do_all_files_dbg(self):
        for index in range(len(self.select_list)):
            self.gen_data_base(index)
            time.sleep(5)
            print(f"Sleeping: Done with index {index}")

     #******************************************************************
    # Caluate side length based on number of particles and particle per 
    # cell
    #
    def calc_side_length(self,num_parts,num_parts_per_cels):
        side_len = 0
        while True:
            side_len += 1
            if (side_len * side_len * side_len * num_parts_per_cels > num_parts):
                break
        ## Add on since particle locations are zero based
        return side_len+1

   #******************************************************************
    # Caluate side length based on number of particles and particle per 
    # cell
    #
    def write_bin_file(self,w_lst):
        try:
            for ii in w_lst:
                self.bin_file.write(ii)
                self.count+=1
        except BaseException as e:
            self.log.log(self,e)
            
    #******************************************************************
    # Create the binary particles file
    # 
    #
    def create_bin_file(self):
        try:
            self.bin_file = open(self.test_bin_name,"wb")
        except BaseException as e:
            self.log.log(self,e)
            return
        self.count = 0
    
    #******************************************************************
    # Always add a null particle to the beginging of the particles
    # bnary file. The particle.exe code ignores 0 so that it can be used
    # to indeicvate an emply ellement of an array.
    #
    def add_null_particle(self,w_list):
        particle_struct = pdata()
        particle_struct.pnum = 0
        particle_struct.ptype = PTYPE_NULL
        w_list.append(particle_struct)
    #******************************************************************
    # Close the binary prticle file after its filled
    # cell
    #
    def close_bin_file(self):
        self.tot_num_collsions = self.collision_count
        self.bin_file.flush()
        self.bin_file.close()
        if(self.bin_file.closed != True):
            self.bobj.log.log("File:{self.test_bin_name} not closed")
        
        file_size = os.path.getsize(self.test_bin_name)
        print(f"The file size is: {file_size} bytes")
    #******************************************************************
    # Calulate the cell and particle propeties of the study
    #
    #     
    #******************************************************************
    def gen_data_base(self,index,progress_callback=None):
        self.index = index
        ret = 0
        if(self.calculate_test_properties() != 0):
            return
        if self.itemcfg.test_files_only == False:
            self.create_bin_file()  
            self.collsion_count_check = 0
            ret = self.do_cells(progress_callback)
            self.close_bin_file()
        
        self.write_test_file()
        col_ary_size = self.cell_occupancy_list_size
        
        if self.itemcfg.test_files_only == False:
            if self.itemcfg.particle_enumeration == 'random':
                self.sort_write_random()
            pu = ParticleUtilities(self.side_length,col_ary_size)

            self.log.log(self,f"num_cells={self.num_cells},max_cell_location = <{self.max_cell_location[0]},{self.max_cell_location[0]},{self.max_cell_location[0]}>")
            cell_index = pu.ArrayToIndex(self.max_cell_location)
            self.log.log(self,f"max_cell_index = <{cell_index}> total cells ")
        self.log.log(self,f"Collisions per cell:{self.num_collisions_per_cell}. Collsion pairs per cell:{self.num_collisions_per_cell/2}")
        self.log.log(self,f"Total Particles: {self.particle_count},Calculated Collisions:{self.tot_num_collsions}, Counted Collsions:{self.collision_count}")
        
        self.log.log(self,f"Total Particles: {self.particle_count},Calculated Collisions:{self.tot_num_collsions}, Counted Collsions:{self.collision_count}")
        self.log.log(self,"=========================================================\n")
        return ret    
    
    #******************************************************************
    # Iterate though the cells and place partiucles 
    #
    #     
    #******************************************************************
    def do_cells(self,progress_callback):
        self.old_rx = 0.0
        self.old_ry = 0.0
        self.old_rz = 0.0
        self.num_cells = 0
        if self.itemcfg.particle_enumeration == 'random':
            self.rand_data = self.gen_random_numbers_in_range(1, self.number_particles+1, self.number_particles)    
        if self.itemcfg.particle_enumeration == 'scale':
            self.last_max_scale = self.number_particles
        self.collision_count = 0
        ret = 0
        self.w_list = []
        self.particle_count = 0
        self.add_null_particle(self.w_list)
        ########################################################
        # This only happens here. The side_length is n
        # but since cells start at zero they go from 0 to n-1
        z_range = self.cell_z_len-1
        y_range = self.cell_y_len-1
        z_range = self.cell_x_len-1
        
        ########################################################
        for zz in range(z_range):
            ppc = float(self.particle_count/self.number_particles)*100.0
            if progress_callback!= None:
                progress_callback.emit(ppc)
            else:
                print(f"{ppc:.2f}")
            for yy in range(y_range):
                for xx in range(z_range):
                    self.collsions_in_cell_count = 0
                    self.particles_in_cell_count = 0
                    # Inside a single cell. Process single cell
                    for layer in range(self.particles_in_layers):
                        for row in range(self.particles_in_row): 
                            for col in range(self.particles_in_col):        
                                if self.flg_stop == True:
                                    return 1
                                ret = self.place_particles(xx,yy,zz,row,col,layer,self.w_list)
                                if ret == 3:
                                    if len(self.w_list) > 0:
                                        self.write_bin_file(self.w_list)
                                        #print(f"{self.collsion_count_check}")
                                    return 0
                                elif ret == 4:
                                    return 4
                                if len(self.w_list) >= self.itemcfg.write_block_len:
                                    self.write_bin_file(self.w_list)
                                    self.w_list.clear()
        self.write_bin_file(self.w_list)
        return 0
 #******************************************************************
    # Write the tst files taht are read by particle.exe for tests
    # 
    #
    def write_test_file(self):

        try:
            f = open(self.test_file_name,'w')
        except BaseException as e:
            raise BaseException(f"Can't open testfile {self.test_file_name} err{e}")
        fstr = f"index = {self.index};\n"     
        f.write(fstr)
        # size lengths must be plus 1 since the cell locations start as <0,0,0>
        # THIS is the only place you so this - The vulkan code nees to check this
        fstr = f"CellAryW = {self.cell_x_len};\n"     
        f.write(fstr)
        fstr = f"CellAryH = {self.cell_y_len};\n"     
        f.write(fstr)
        fstr = f"CellAryL = {self.cell_z_len};\n"     
        f.write(fstr)
        fstr = f"radius = {self.radius};\n"
        f.write(fstr)
        fstr = f"particles_per_cell = {self.particles_in_cell};\n"
        f.write(fstr)
        fstr = f"num_particles = {self.number_particles};\n"
        f.write(fstr)
        fstr = f"num_particle_colliding = {self.tot_num_collsions};\n"
        f.write(fstr)
        fstr = f"exp_collisions_per_cell = {self.num_collisions_per_cell};\n"
        f.write(fstr)
        fstr = f"act_collisions_per_cell = {self.collsion_count_check};\n"
        f.write(fstr)
        fstr = f"particles_in_row = {self.particles_in_row};\n"
        f.write(fstr)
        fstr = f"particle_data_bin_file = \"{self.test_bin_name}\";\n"
        f.write(fstr)
        fstr = f"report_file = \"{ self.report_file}\";\n"
        f.write(fstr)
        fstr = f"collsion_density = {float(self.select_list[self.index]['cdens'])};\n"
        f.write(fstr)
        fstr = f"pdensity = 0;\n"
        f.write(fstr)
        fstr = f"workGroupsx = {self.select_list[self.index]['wx']};\n"
        f.write(fstr)
        fstr = f"workGroupsy = {self.select_list[self.index]['wy']};\n"
        f.write(fstr)
        fstr = f"workGroupsz = {self.select_list[self.index]['wz']};\n"
        f.write(fstr)
        fstr = f"cell_occupancy_list_size = {self.cell_occupancy_list_size};\n"
        f.write(fstr)
        f.flush()
        f.close()
