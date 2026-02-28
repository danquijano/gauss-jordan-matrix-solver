class LinearSystemController:
    def __init__(self, model, view):
        self.model = model
        self.view = view
        
        # Bind "Solve" button
        self.view.solve_button.config(command=self.solve_system)
        # Bind "Generate matrix" button
        self.view.generate_button.config(command=self.generate_matrix)

    def generate_matrix(self):
        try:
            self.view._generate_matrix_inputs()
            self.view.output_text.delete("1.0", "end")
        except Exception as e:
            self.view.show_error(f"Error generating matrix: {str(e)}")

    def solve_system(self):
        try:
            matrix = self.view.get_matrix_from_entries()
            
            if not matrix or not matrix[0]:
                raise ValueError("The matrix is empty. Please enter values.")
            
            expected_cols = len(matrix[0])
            for i, row in enumerate(matrix):
                if len(row) != expected_cols:
                    raise ValueError(
                        f"Row {i+1} has {len(row)} elements, expected {expected_cols}."
                    )
            
            steps, solution_type, solution = self.model.solve(matrix)

            self.view.output_text.delete("1.0", "end")
            
            for step in steps:
                self.view.show_output(step)

            self.view.show_output(f"\n{'='*48}")
            self.view.show_output(f"SYSTEM TYPE: {solution_type}")
            self.view.show_output(f"{'='*48}\n")

            if solution:
                self.view.show_output("SYSTEM SOLUTION:")
                for var, val in solution.items():
                    self.view.show_output(f"  {var} = {val}")
            else:
                if "inconsistent" in solution_type.lower():
                    self.view.show_output("The system has NO solution.")
                elif "indeterminate" in solution_type.lower():
                    self.view.show_output("The system has INFINITE solutions.")

        except ValueError as ve:
            self.view.show_error(str(ve))
        except Exception as e:
            self.view.show_error(f"Unexpected error: {str(e)}")