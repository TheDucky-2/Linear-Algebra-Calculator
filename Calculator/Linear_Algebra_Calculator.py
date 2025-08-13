import numpy as np

class Linear_Algebra_Calculator:

    def __init__(self):

        print("__Numpy Linear Algebra Calculator__\n")
        print("Operations:\n")
        print("1. Vector Addition")
        print("2. Vector Subtraction")
        print("3. Scalar Multiplication")
        print("4. Matrix Addition")
        print("5. Matrix Subtraction")
        print("6. Matrix Multiplication")
        print("7. Determinant")
        print("8. Transpose")
        print("9. Inverse")
        print("10. Solve Linear Systems")

    def vector_add(self, A, B):

        return np.array(A) + np.array(B)

    def vector_sub(self, A, B):

        return np.array(A) - np.array(B)

    def scalar_mult(self, A, scalar):

        return np.array(A) * scalar

    def matrix_add(self, A, B):

        return np.array(A) + np.array(B)

    def matrix_sub(self, A, B):

        return np.array(A) - np.array(B)

    def matrix_mul(self, A, B):

        return np.array(A) @ np.array(B)

    def determinant(self, A):

        # to compute the determinant, the matrix must be a square
        A = np.array(A)

        if A.shape[0] != A.shape[1]:

            raise ValueError('A matrix must be a square to compute a determinant')

        return np.linalg.det(A)

    def transpose(self, A):

        return np.array(A).T

    def inverse(self, A):
        
        A = np.array(A)

        if A.shape[0] != A.shape[1]:

            raise ValueError('A matrix must be a square to compute an inverse')

        return np.linalg.inv(A)

    def solve_linear_systems(self, A, v):

        A = np.array(A)
        v = np.array(v)

        if A.shape[0] != A.shape[1]:

            x, residuals, rank, s = np.linalg.lstsq(A, v, rcond=None)

            return x
        
        else:

            return np.linalg.solve(A, v)
     
    def run_command(self, command:str)->str:

        try:

            parts = command.strip().split(maxsplit=1)
            operation = parts[0].lower()
            args_str = parts[1] if len(parts) > 1 else 0

            if operation in ['vector_add', 'vector_sub', 'matrix_add', 'matrix_sub', 'matrix_mul']:

                A_str , B_str = args_str.split(',')

                A = eval(A_str)
                B = eval(B_str)

                if operation == 'vector_add':
                    result = self.vector_add(A, B)
                
                elif operation == 'vector_sub':
                    result = self.solve_linear_systemsvector_sub(A, B)

                elif operation == 'matrix_add':
                    result = self.matrix_add(A, B)

                elif operation == 'matrix_sub':
                    result = self.matrix_sub(A, B)

                elif operation == 'matrix_mul':
                    result = self.matrix_mul(A, B)


            elif operation == 'scalar_mult':
                
                vector_str, scalar_str = args_str.split(',')
                vector = eval(vector_str)
                scalar = eval(scalar_str)

                result = self.scalar_mult(vector, scalar)

            
            elif operation in ['determinant', 'inverse', 'transpose']:

                A = eval(args_str)

                if operation == 'determinant':
                    
                    result = self.determinant(A)

                if operation == 'inverse':

                    result = self.inverse(A)
                
                if operation == 'transpose':

                    result = self.transpose(A)
            
            elif operation == 'solve_linear_systems':

                A_str, vector_str = args_str.split(';')

                A = eval(A_str)
                vector = eval(vector_str)

                result = self.solve_linear_systems(A, v) 

            else:
                return f"Operation {operation} not supported in the calculator."

            return str(result)

        except Exception as e:
            return f"Error: {e}"
            
    

