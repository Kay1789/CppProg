"""
C++ Programming Error Advisor knowledge base.

Focused on C++ Fundamentals and Object-Oriented Programming (OOP):
- 100 symptom description assertions
- 100 issue description assertions (with domain category)
- 100 recommended action assertions
- 4 opposite symptom pair assertions
- 100 diagnostic rules mapping required symptoms to C++ diagnoses
"""

# -- first 100 facts: symptom descriptions --
SYMPTOM_DESCRIPTIONS = {
    "compile_error": "The program fails to compile and shows a compiler error message.",
    "linker_error": "The code compiles, but the build fails during the linking stage.",
    "builds_cleanly": "The program compiles and links without any compiler or linker errors.",
    "crash_at_runtime": "The program crashes or stops working while it is running.",
    "infinite_loop_hang": "The program gets stuck in a loop that never finishes.",
    "loop_never_executes": "A loop body does not run even a single time.",
    "garbage_output": "The program prints strange or random unexpected numbers.",
    "wrong_calculation": "The program runs but calculates the wrong numeric answer.",
    "error_after_class_or_struct": "The compiler shows an error right after a class or struct closing brace.",
    "expected_semicolon_msg": "The compiler reports an expected ';' before the next line or token.",
    "undeclared_cout_or_cin": "The compiler says cout, cin, or endl was not declared in this scope.",
    "missing_iostream_include": "The file uses cout or cin without #include <iostream> at the top.",
    "missing_std_namespace": "cout, cin, or string is written without std:: or using namespace std;.",
    "missing_closing_brace": "A function, loop, or class is missing its closing curly brace }.",
    "unexpected_eof_msg": "The compiler reports unexpected end of file while parsing.",
    "unclosed_block_comment": "A multi-line comment /* is started but never closed with */.",
    "unclosed_string_quote": "A string literal is missing its closing double quote.",
    "smart_quote_copied": "Code copied from slides or a document contains curved quotes or special symbols.",
    "stray_character_msg": "The compiler reports a stray character or invalid symbol in the program.",
    "case_mismatch_identifier": "A variable or function is written with different uppercase or lowercase letters.",
    "undeclared_identifier_msg": "The compiler reports that a variable or function name is undeclared.",
    "keyword_used_as_name": "A C++ reserved word like int, class, new, or return is used as a variable name.",
    "digit_starts_variable": "A variable name starts with a number such as 1stValue.",
    "redeclared_in_same_scope": "The same variable name is declared twice inside the same block.",
    "redefinition_error_msg": "The compiler reports redefinition or multiple declaration of an identifier.",
    "header_included_twice": "A custom header file is included multiple times without an include guard.",
    "header_not_found_msg": "The compiler reports No such file or directory for an #include line.",
    "uninitialized_local_var": "A local variable is used in a calculation or printed before any value is assigned.",
    "both_operands_integers": "Two int variables or integer numbers are divided using the / operator.",
    "decimal_part_lost": "The decimal portion of a division or float value is cut off and becomes zero.",
    "float_assigned_to_int": "A float or double value with decimals is stored inside an int variable.",
    "modulo_on_float": "The remainder operator % is used with float or double operands.",
    "invalid_operands_error": "The compiler reports invalid operands of types to a binary operator.",
    "divide_by_zero_value": "A number is divided by zero or modulo by zero during execution.",
    "const_var_modified": "The code tries to assign a new value to a variable declared with const.",
    "read_only_assign_error": "The compiler reports assignment of read-only variable or location.",
    "int_limit_exceeded": "An arithmetic calculation exceeds the maximum limit of a standard 32-bit int.",
    "chained_comparison_used": "An if condition writes a mathematical range like 0 < x < 10 directly.",
    "condition_always_true": "An if branch executes every time even when the condition should be false.",
    "single_equals_in_if": "A single = sign is used inside an if condition instead of ==.",
    "char_in_double_quotes": "A char variable is assigned a double-quoted string instead of single quotes.",
    "single_quote_multi_char": "Multiple characters are placed inside single quotes instead of double quotes.",
    "type_conversion_error": "The compiler reports invalid conversion between incompatible types.",
    "bitwise_in_condition": "A single & or | is used instead of && or || in a boolean condition.",
    "semicolon_after_if": "A semicolon is placed right after if (condition); before the block.",
    "dangling_else_error": "The compiler reports 'else' without a previous 'if'.",
    "missing_switch_break": "A switch case does not have a break; statement at the end.",
    "next_case_also_runs": "Matching one case in a switch statement also executes the cases below it.",
    "var_in_case_no_braces": "A new variable is declared and initialized inside a switch case without { } braces.",
    "crosses_init_error": "The compiler reports jump to case label crosses initialization.",
    "float_in_switch": "A float, double, or string variable is passed into switch (...).",
    "switch_quantity_error": "The compiler reports switch quantity is not an integer.",
    "semicolon_after_loop": "A semicolon is placed directly after while (condition); or for (...);.",
    "loop_counter_not_updated": "A while loop checks a counter variable that is never changed inside the loop.",
    "wrong_loop_direction": "A for loop increments i++ when it should decrement i--, or uses the wrong condition.",
    "break_outside_loop": "A break or continue statement is placed inside an if block that is not in a loop or switch.",
    "uninitialized_sum_var": "A sum or total variable used inside a loop was not initialized to 0.",
    "function_after_main": "A function is defined below main() without a prototype declared above main().",
    "missing_return_value": "A non-void function finishes without returning a value on all paths.",
    "pass_by_value_param": "A function modifies its parameter without using a reference & or pointer *.",
    "caller_var_unchanged": "A variable passed to a function keeps its old value back in main().",
    "default_arg_redefined": "Default parameter values are written in both the function prototype and definition.",
    "arg_count_mismatch": "A function is called with too few or too many arguments.",
    "ambiguous_overload_msg": "The compiler reports call of overloaded function is ambiguous.",
    "missing_recursion_base": "A recursive function calls itself without a reachable stopping condition.",
    "array_index_hit_size": "A loop accesses array elements up to index <= size instead of < size.",
    "negative_array_index": "An array is accessed with a negative index value.",
    "array_init_too_many": "An initializer list provides more elements than the declared fixed array size.",
    "sizeof_array_param": "sizeof() is used on an array parameter inside a function to find its length.",
    "array_assigned_with_eq": "One raw array is assigned to another using arr1 = arr2.",
    "comma_in_2d_index": "A 2D array is indexed with a comma like matrix[i, j] instead of matrix[i][j].",
    "cin_stops_at_space": "cin >> reads only the first word of a full name or sentence containing spaces.",
    "getline_skipped_input": "getline(cin, str) skips waiting for user input right after cin >> var.",
    "wrong_stream_arrows": "cout is written with >> or cin is written with <<.",
    "cin_letters_for_int": "The user enters letters when cin >> expects an int or float variable.",
    "missing_string_header": "std::string or getline is used without #include <string>.",
    "cstrings_compared_eq": "Two char[] C-strings are compared using == instead of strcmp().",
    "char_array_no_null": "A char array is initialized with characters but has no room for the '\\0' terminator.",
    "strcpy_into_small_buf": "strcpy or strcat copies a long text into a smaller fixed char array.",
    "file_open_not_checked": "An ifstream or ofstream is used without checking if the file opened successfully.",
    "eof_loop_extra_read": "A while (!file.eof()) loop processes or prints the last line of the file twice.",
    "uninitialized_ptr_used": "A pointer variable is declared without an address and immediately dereferenced with *p.",
    "null_ptr_dereferenced": "A pointer set to nullptr or NULL is dereferenced with *p or p->.",
    "ptr_assigned_int_val": "A pointer is assigned a normal integer variable without the address-of operator &.",
    "return_local_var_addr": "A function returns the address &x of a local variable declared inside it.",
    "ptr_used_after_delete": "A pointer is still accessed or dereferenced after delete ptr; has been called.",
    "delete_called_twice": "delete is called two times on the same pointer address.",
    "array_deleted_no_brackets": "Memory allocated with new int[n] is freed using delete ptr; instead of delete[] ptr;.",
    "new_without_delete": "Memory is allocated with new inside a loop or function and never freed with delete.",
    "private_member_accessed": "Code outside a class tries to access a private variable or method directly.",
    "private_access_error": "The compiler reports that a class member is private within this context.",
    "ctor_has_return_type": "A class constructor is declared with a return type like void or int.",
    "no_default_ctor_error": "The compiler reports no matching function for call to ClassName::ClassName().",
    "param_shadows_member": "A constructor assigns x = x; where the parameter name is identical to the member name.",
    "member_remains_garbage": "Class member variables still hold garbage values after the constructor finishes.",
    "const_method_modifies": "A member function marked const tries to change a class data member.",
    "static_member_no_def": "A static data member is declared inside a class but never defined outside the class.",
    "undefined_reference_msg": "The linker reports undefined reference or unresolved external symbol.",
    "abstract_object_created": "Code tries to create an object of a class that has an unimplemented pure virtual function.",
    "object_passed_by_val": "A derived class object is passed by value to a base class parameter, losing overridden behavior.",
}

# -- second 100 facts: issue descriptions (issue_id -> (category, description)) --
ISSUE_DESCRIPTIONS = {
    # 1. Basic Syntax & Preprocessor (14 issues)
    "missing_class_semicolon": (
        "basic_syntax",
        "In C++, every class or struct definition must end with a semicolon after its closing brace };.",
    ),
    "missing_statement_semicolon": (
        "basic_syntax",
        "A normal C++ statement or variable declaration is missing its terminating semicolon ;.",
    ),
    "missing_iostream_header": (
        "basic_syntax",
        "Using cout, cin, or endl requires including the <iostream> header at the top of the source file.",
    ),
    "missing_std_qualification": (
        "basic_syntax",
        "Standard library objects like cout, cin, and string belong to the std namespace and require std:: or using namespace std;.",
    ),
    "unclosed_curly_brace": (
        "basic_syntax",
        "An opening curly brace { for a function, class, or control block is missing its matching closing brace }.",
    ),
    "unclosed_multiline_comment": (
        "basic_syntax",
        "A block comment started with /* was never closed with */, causing the compiler to treat the rest of the code as a comment.",
    ),
    "unterminated_string_literal": (
        "basic_syntax",
        "A double-quoted string literal is missing its closing quotation mark on the same line.",
    ),
    "copied_smart_quotes_error": (
        "basic_syntax",
        "Curved quotes or non-standard minus signs copied from Word/PDF slides are not valid C++ ASCII characters.",
    ),
    "identifier_case_mismatch": (
        "basic_syntax",
        "C++ is case-sensitive, so myVar, MyVar, and MYVAR are treated as completely different names.",
    ),
    "reserved_keyword_identifier": (
        "basic_syntax",
        "C++ keywords such as class, int, return, new, or double cannot be used as variable or function names.",
    ),
    "invalid_digit_identifier": (
        "basic_syntax",
        "A C++ variable or function name cannot begin with a numeric digit.",
    ),
    "duplicate_variable_declaration": (
        "basic_syntax",
        "Declaring the same variable name more than once in the same scope causes a redefinition compile error.",
    ),
    "missing_header_include_guard": (
        "basic_syntax",
        "When a header file lacks #pragma once or #ifndef guards, including it twice causes class redefinition errors.",
    ),
    "wrong_header_file_name": (
        "basic_syntax",
        "The #include filename is misspelled or located in a different folder than the source file.",
    ),

    # 2. Variables, Data Types & Operators (14 issues)
    "uninitialized_variable_read": (
        "variables_operators",
        "Local variables in C++ are not automatically set to zero; reading them before assignment produces garbage values.",
    ),
    "integer_division_loss": (
        "variables_operators",
        "Dividing two integers (such as 5 / 2) performs integer division in C++ and drops the decimal part.",
    ),
    "implicit_float_to_int_truncation": (
        "variables_operators",
        "Storing a floating-point result into an int variable permanently strips away all digits after the decimal point.",
    ),
    "invalid_float_modulo": (
        "variables_operators",
        "The C++ remainder operator % only works with integer types and cannot be applied to float or double values.",
    ),
    "division_by_zero_value_crash": (
        "variables_operators",
        "Dividing an integer by 0 or taking % 0 causes undefined behavior and immediately crashes the program.",
    ),
    "const_variable_reassignment": (
        "variables_operators",
        "A variable declared with the const keyword is read-only and cannot be modified after initialization.",
    ),
    "integer_arithmetic_overflow": (
        "variables_operators",
        "When an int calculation exceeds 2,147,483,647, it overflows and wraps around to an incorrect negative or garbage number.",
    ),
    "chained_relational_operator_bug": (
        "variables_operators",
        "Writing 0 < x < 10 evaluates (0 < x) to 0 or 1 first, and then compares 0 or 1 < 10, which is always true.",
    ),
    "char_assigned_string_literal": (
        "variables_operators",
        "Double quotes create a const char* string literal, which cannot be stored in a single char variable.",
    ),
    "multichar_single_quote_literal": (
        "variables_operators",
        "Single quotes are meant for a single char only; placing word text inside single quotes creates an invalid multi-character literal.",
    ),
    "bitwise_operator_in_logic": (
        "variables_operators",
        "Using bitwise & or | instead of logical && or || can evaluate wrong truth conditions in expressions.",
    ),
    "float_precision_comparison": (
        "variables_operators",
        "Decimal values like 0.1 + 0.2 have tiny binary rounding differences in float/double, causing direct comparisons to fail.",
    ),
    "incompatible_type_assignment": (
        "variables_operators",
        "Assigning incompatible data types (such as a string or pointer to an int) fails C++ static type checking.",
    ),
    "uninitialized_variable_math": (
        "variables_operators",
        "Using an uninitialized local variable inside a math formula produces wrong and unpredictable calculation results.",
    ),

    # 3. Control Flow: Conditionals & Loops (14 issues)
    "assignment_in_if_condition": (
        "control_flow",
        "Writing if (x = 5) assigns 5 to x and evaluates to true instead of checking whether x equals 5.",
    ),
    "stray_semicolon_after_if": (
        "control_flow",
        "A semicolon right after if (condition); terminates the if statement early, so the following block runs unconditionally.",
    ),
    "else_without_matching_if": (
        "control_flow",
        "An else block fails to compile when a stray semicolon or extra closing brace separates it from its matching if.",
    ),
    "switch_case_fallthrough": (
        "control_flow",
        "Omitting break; at the end of a switch case causes execution to fall through and run the next case labels too.",
    ),
    "switch_case_unbraced_variable": (
        "control_flow",
        "Declaring and initializing a variable directly inside a case label without { } curly braces is rejected by the C++ compiler.",
    ),
    "non_integer_switch_expression": (
        "control_flow",
        "C++ switch statements only accept int, char, or enum expressions and cannot switch on float, double, or string.",
    ),
    "stray_semicolon_after_loop": (
        "control_flow",
        "Placing a semicolon right after while (cond); or for (...); creates an empty loop body that can freeze the program.",
    ),
    "skipped_for_loop_body": (
        "control_flow",
        "A loop with a false starting condition never enters its body even once.",
    ),
    "missing_while_loop_update": (
        "control_flow",
        "Forgetting to update the loop condition variable inside a while loop causes it to repeat forever.",
    ),
    "wrong_loop_step_direction": (
        "control_flow",
        "Incrementing instead of decrementing the loop counter moves away from the stop condition and causes an infinite loop.",
    ),
    "wrong_loop_condition_bound": (
        "control_flow",
        "Writing the opposite relational operator (< instead of >) in a for loop condition causes the loop to stop before running.",
    ),
    "misplaced_break_or_continue": (
        "control_flow",
        "The break and continue statements can only be used inside loops (and break inside switch), not in standalone if blocks.",
    ),
    "uninitialized_loop_accumulator": (
        "control_flow",
        "Adding values to a sum variable (sum += x) without initializing sum = 0 starts from a random stack number.",
    ),
    "uninitialized_product_accumulator": (
        "control_flow",
        "Accumulating a sum or product inside a loop with an uninitialized variable produces an incorrect final total.",
    ),

    # 4. Functions & Arrays (16 issues)
    "undeclared_function_below_main": (
        "functions_arrays",
        "Calling a function inside main() before the compiler has seen its declaration or prototype causes an undeclared identifier error.",
    ),
    "missing_function_body_link_error": (
        "functions_arrays",
        "Declaring a function prototype without providing its function definition causes an undefined reference linker error.",
    ),
    "missing_nonvoid_return": (
        "functions_arrays",
        "A function declared to return int, double, or another value finishes without a return statement, yielding garbage output.",
    ),
    "missing_return_compile_error": (
        "functions_arrays",
        "Failing to return a value from a value-returning function can trigger a compiler error or broken calculation.",
    ),
    "pass_by_value_modification_bug": (
        "functions_arrays",
        "By default C++ passes arguments by value (making a copy), so changes to the parameter inside the function do not affect the caller.",
    ),
    "duplicate_default_arguments": (
        "functions_arrays",
        "C++ only allows default parameter values to be specified once—either in the function prototype or the definition, not both.",
    ),
    "function_argument_count_mismatch": (
        "functions_arrays",
        "Calling a function with more or fewer arguments than its parameter list requires causes a compile error.",
    ),
    "ambiguous_overloaded_call": (
        "functions_arrays",
        "Passing arguments that match multiple overloaded functions equally well (such as int/double mix) causes an ambiguity error.",
    ),
    "infinite_recursion_crash": (
        "functions_arrays",
        "A recursive function without a working base case calls itself endlessly until the call stack overflows and crashes.",
    ),
    "array_off_by_one_out_of_bounds": (
        "functions_arrays",
        "An array of size N has valid indices 0 to N-1; accessing index N (using <= N in a loop) reads or writes invalid memory.",
    ),
    "array_out_of_bounds_garbage": (
        "functions_arrays",
        "Reading element index N of an N-element array accesses memory past the end of the array and prints garbage values.",
    ),
    "negative_array_index_crash": (
        "functions_arrays",
        "Indexing an array with a negative number accesses memory before the start of the array and causes a runtime crash.",
    ),
    "excess_array_initializers": (
        "functions_arrays",
        "Providing more values in { ... } than the fixed array size declared in square brackets causes a compile error.",
    ),
    "array_parameter_sizeof_bug": (
        "functions_arrays",
        "When an array is passed to a function, it decays into a pointer, so sizeof(arr) gives pointer size instead of array length.",
    ),
    "direct_array_assignment_error": (
        "functions_arrays",
        "C++ raw arrays cannot be assigned directly with =; elements must be copied one by one in a loop.",
    ),
    "comma_operator_in_2d_array": (
        "functions_arrays",
        "Writing arr[i, j] uses the comma operator instead of 2D indexing; C++ requires separate brackets arr[i][j].",
    ),

    # 5. Strings, Console I/O & File I/O (10 issues)
    "cin_extraction_whitespace_stop": (
        "strings_io",
        "The >> extraction operator stops reading as soon as it encounters a space, tab, or newline.",
    ),
    "getline_after_cin_newline_bug": (
        "strings_io",
        "cin >> leaves a newline character '\\n' in the input buffer, which the next getline() reads immediately as an empty string.",
    ),
    "reversed_stream_operator_arrows": (
        "strings_io",
        "Using >> with cout or << with cin reverses the stream direction and fails compilation.",
    ),
    "cin_fail_infinite_loop": (
        "strings_io",
        "Entering text when cin >> expects a number puts cin into a fail state and leaves the bad input in the buffer, causing an infinite loop.",
    ),
    "missing_string_header_include": (
        "strings_io",
        "Using std::string operations or getline() without #include <string> causes compiler errors.",
    ),
    "cstring_pointer_equality_bug": (
        "strings_io",
        "Comparing two char[] C-strings with == compares their memory addresses rather than their text characters.",
    ),
    "unterminated_char_array_print": (
        "strings_io",
        "Printing a char[] array that lacks a null terminator '\\0' keeps reading adjacent memory and prints garbage characters.",
    ),
    "cstring_copy_buffer_overflow": (
        "strings_io",
        "Copying a string into a char array that is too small overwrites surrounding stack memory and crashes the program.",
    ),
    "unchecked_file_stream_open": (
        "strings_io",
        "Reading from an ifstream when the file path does not exist fails silently and leaves variables with garbage or default values.",
    ),
    "file_eof_loop_duplicate_line": (
        "strings_io",
        "eof() only becomes true after a read fails, so while (!file.eof()) runs one extra iteration at the end of the file.",
    ),

    # 6. Pointers & Dynamic Memory (10 issues)
    "wild_uninitialized_pointer_crash": (
        "pointers_memory",
        "Dereferencing a pointer that was never assigned a valid variable or heap address crashes the program immediately.",
    ),
    "null_pointer_dereference_crash": (
        "pointers_memory",
        "Dereferencing a pointer whose value is nullptr or NULL causes an immediate runtime segmentation fault.",
    ),
    "missing_address_of_operator": (
        "pointers_memory",
        "Assigning a regular variable to a pointer without & (e.g., int* p = x;) fails to compile because a pointer expects an address.",
    ),
    "dangling_local_address_return": (
        "pointers_memory",
        "A local variable is destroyed when its function finishes, so returning &localVar leaves a dangling pointer to invalid stack memory.",
    ),
    "returned_local_pointer_garbage": (
        "pointers_memory",
        "Reading from a returned pointer to a local stack variable yields garbage values after the function stack frame is reused.",
    ),
    "use_after_delete_dereference": (
        "pointers_memory",
        "Accessing *ptr after delete ptr; reads or writes memory that has already been returned to the heap.",
    ),
    "double_delete_memory_crash": (
        "pointers_memory",
        "Calling delete twice on the same pointer corrupts dynamic memory management and crashes the program.",
    ),
    "mismatched_new_array_delete": (
        "pointers_memory",
        "Dynamic arrays allocated with new Type[n] must be deallocated with delete[] ptr, not scalar delete ptr.",
    ),
    "unfreed_dynamic_memory_leak": (
        "pointers_memory",
        "Allocating memory with new without a matching delete wastes heap memory and can freeze long-running programs.",
    ),
    "uninitialized_pointer_garbage_read": (
        "pointers_memory",
        "Reading through a pointer that was never properly initialized produces garbage output or crashes.",
    ),

    # 7. Classes & Object-Oriented Programming (22 issues)
    "private_class_member_access": (
        "oop_classes",
        "Members of a C++ class are private by default and cannot be accessed directly from main() or outside the class.",
    ),
    "default_private_inheritance_access": (
        "oop_classes",
        "Using class Derived : Base without the public keyword makes all inherited base members private inside Derived.",
    ),
    "constructor_with_return_type": (
        "oop_classes",
        "Constructors in C++ must have the exact class name and cannot specify any return type, not even void.",
    ),
    "missing_default_constructor": (
        "oop_classes",
        "Once you define a parameterized constructor, the compiler no longer generates a default no-argument constructor automatically.",
    ),
    "missing_base_default_constructor": (
        "oop_classes",
        "If a base class only has a parameterized constructor, the derived constructor must call it explicitly in its initializer list.",
    ),
    "constructor_parameter_shadowing": (
        "oop_classes",
        "Writing x = x; inside a constructor assigns the parameter to itself, leaving the class member variable uninitialized.",
    ),
    "uninitialized_class_member_math": (
        "oop_classes",
        "When constructor parameter shadowing leaves class attributes uninitialized, class methods compute wrong calculations.",
    ),
    "modifying_member_in_const_method": (
        "oop_classes",
        "A member function declared with const at the end is not allowed to modify any normal data members of the class.",
    ),
    "calling_nonconst_on_const_object": (
        "oop_classes",
        "A const class object can only call member functions that are explicitly marked const.",
    ),
    "undefined_static_class_member": (
        "oop_classes",
        "A non-inline static data member declared inside a class must also be defined once outside the class in global scope.",
    ),
    "missing_class_method_definition": (
        "oop_classes",
        "Declaring a member function inside a class without writing its ClassName::Method() body causes a linker error.",
    ),
    "shallow_copy_pointer_crash": (
        "oop_classes",
        "When a class owns dynamic memory via a pointer, the default copy constructor copies only the pointer address, causing double delete when both objects destruct.",
    ),
    "shallow_copy_dangling_member": (
        "oop_classes",
        "After a shallow-copied object is destroyed and calls delete in its destructor, the remaining object holds a dangling pointer.",
    ),
    "abstract_class_instantiation_error": (
        "oop_classes",
        "A class with at least one pure virtual function (virtual void func() = 0;) is abstract and cannot be instantiated directly.",
    ),
    "derived_missing_pure_virtual": (
        "oop_classes",
        "If a derived class does not override all pure virtual functions of its base class, the derived class also remains abstract.",
    ),
    "object_slicing_by_value": (
        "oop_classes",
        "Passing a derived object by value to a Base parameter copies only the Base portion and slices off overridden derived behavior.",
    ),
    "non_virtual_base_method_call": (
        "oop_classes",
        "When a base class method is not marked virtual, calling it through a Base reference or value executes the Base version instead of the Derived version.",
    ),
    "infinite_recursive_override_call": (
        "oop_classes",
        "Calling display() instead of Base::display() inside a derived class override calls the derived function itself recursively forever.",
    ),
    "multiple_inheritance_ambiguity": (
        "oop_classes",
        "Inheriting from two base classes that have a function with the same name makes calling that function ambiguous without scope resolution.",
    ),
    "overloaded_constructor_ambiguity": (
        "oop_classes",
        "Having both a default constructor and a constructor where all parameters have default values makes ClassName obj; ambiguous.",
    ),
    "deleted_base_without_virtual_dtor": (
        "oop_classes",
        "Deleting a derived class object through a Base* pointer when the Base destructor is not virtual skips the derived destructor and leaks resources.",
    ),
    "uninitialized_class_attribute_print": (
        "oop_classes",
        "Printing class data members when the constructor did not initialize them outputs random stack garbage values.",
    ),
}

# -- third 100 facts: recommended next steps --
RECOMMENDED_ACTIONS = {
    "missing_class_semicolon": [
        "Place a semicolon ; immediately after the closing curly brace } of your class or struct definition."
    ],
    "missing_statement_semicolon": [
        "Check the reported error line and the line right above it, and add the missing semicolon ; at the end of the statement."
    ],
    "missing_iostream_header": [
        "Add #include <iostream> at the very top of your .cpp file before using cout, cin, or endl."
    ],
    "missing_std_qualification": [
        "Add using namespace std; after your #include lines, or write std::cout, std::cin, and std::endl."
    ],
    "unclosed_curly_brace": [
        "Check every opening { in your functions, if/else blocks, loops, and classes to make sure each one has a matching closing }."
    ],
    "unclosed_multiline_comment": [
        "Add the closing */ at the end of your comment block so the compiler does not ignore the code below it."
    ],
    "unterminated_string_literal": [
        "Close the string literal with a matching double quote \" on the same line."
    ],
    "copied_smart_quotes_error": [
        "Delete the curved quotes or special dashes copied from PDF/Word and retype them using standard keyboard quotes \" and minus -."
    ],
    "identifier_case_mismatch": [
        "Check the exact uppercase and lowercase spelling of your variable or function declaration and match it everywhere."
    ],
    "reserved_keyword_identifier": [
        "Rename the variable so it does not use a reserved C++ keyword (for example, use studentClass instead of class)."
    ],
    "invalid_digit_identifier": [
        "Start the variable name with a letter or underscore (for example, value1 instead of 1value)."
    ],
    "duplicate_variable_declaration": [
        "Remove the data type keyword when reassigning an existing variable (write x = 20; instead of int x = 20;)."
    ],
    "missing_header_include_guard": [
        "Add #pragma once at the top of your header (.h) file, or wrap it in #ifndef MY_HEADER_H / #define MY_HEADER_H ... #endif."
    ],
    "wrong_header_file_name": [
        "Check the exact spelling of the header file name and use double quotes #include \"myheader.h\" for files in your project folder."
    ],
    "uninitialized_variable_read": [
        "Always assign an initial value when declaring local variables (for example, int count = 0;)."
    ],
    "integer_division_loss": [
        "Convert at least one operand to float or double before dividing, such as (double)a / b or a / 2.0."
    ],
    "implicit_float_to_int_truncation": [
        "Change the receiving variable's data type from int to double or float so decimal digits are preserved."
    ],
    "invalid_float_modulo": [
        "Use integer variables with the % operator, or use fmod(a, b) from <cmath> for floating-point remainders."
    ],
    "division_by_zero_value_crash": [
        "Add an if check (if (denominator != 0)) before performing division / or modulo %."
    ],
    "const_variable_reassignment": [
        "Remove the const keyword if the variable needs to change, or use a separate non-const variable."
    ],
    "integer_arithmetic_overflow": [
        "Use a larger integer type such as long long instead of int for large products, sums, or factorials."
    ],
    "chained_relational_operator_bug": [
        "Combine two separate comparisons with the logical AND operator: if (x > 0 && x < 10)."
    ],
    "char_assigned_string_literal": [
        "Use single quotes for a single character (char grade = 'A';) or change the variable type to string for double quotes."
    ],
    "multichar_single_quote_literal": [
        "Use double quotes \"...\" with a string or char[] variable when storing more than one character."
    ],
    "bitwise_operator_in_logic": [
        "Replace single & with && (logical AND) and single | with || (logical OR) inside boolean conditions."
    ],
    "float_precision_comparison": [
        "Use double instead of float for higher precision, and check if the difference between two decimals is very small (fabs(a - b) < 0.0001)."
    ],
    "incompatible_type_assignment": [
        "Make sure the value on the right side of = matches the declared data type of the variable on the left."
    ],
    "uninitialized_variable_math": [
        "Initialize every input variable (e.g., int x = 0;) or read its value with cin >> x before using it in a formula."
    ],
    "assignment_in_if_condition": [
        "Replace the single assignment sign = with the double equality operator == inside if (x == 5)."
    ],
    "stray_semicolon_after_if": [
        "Remove the accidental semicolon right after if (condition) so the curly brace block belongs to the if statement."
    ],
    "else_without_matching_if": [
        "Remove any semicolon after if (condition) and check that the if block's curly braces { } are properly balanced before else."
    ],
    "switch_case_fallthrough": [
        "Add a break; statement at the end of each case block in your switch statement."
    ],
    "switch_case_unbraced_variable": [
        "Wrap the code inside that case label with curly braces: case 1: { int x = 10; ... break; }."
    ],
    "non_integer_switch_expression": [
        "Use an int, char, or enum inside switch(...), or rewrite the check using if / else if statements for float or string."
    ],
    "stray_semicolon_after_loop": [
        "Delete the extra semicolon at the end of while (condition); or for (...); so the loop body actually executes."
    ],
    "skipped_for_loop_body": [
        "Check your loop starting value and condition (for example, i = 0; i < n) so the condition is true on the first iteration."
    ],
    "missing_while_loop_update": [
        "Increment or update the loop control variable (such as i++;) before the closing brace of the while loop."
    ],
    "wrong_loop_step_direction": [
        "Verify that your loop update (i++ vs i--) moves the counter toward the loop termination condition."
    ],
    "wrong_loop_condition_bound": [
        "Use i < n when counting up from 0, and use i >= 0 when counting down with i--."
    ],
    "misplaced_break_or_continue": [
        "Use break or continue only inside a for/while/do-while loop (or break inside switch); use return to exit a function early."
    ],
    "uninitialized_loop_accumulator": [
        "Initialize your accumulator variable to zero before the loop starts: int sum = 0;."
    ],
    "uninitialized_product_accumulator": [
        "Initialize sum variables to 0 (int sum = 0;) and product/factorial variables to 1 (int prod = 1;) before the loop."
    ],
    "undeclared_function_below_main": [
        "Add a function prototype declaration above main() (e.g., int add(int a, int b);) or move the full function above main()."
    ],
    "missing_function_body_link_error": [
        "Write the complete function body matching the prototype's exact name and parameter types."
    ],
    "missing_nonvoid_return": [
        "Add a return result; statement at the end of the function, or change the return type to void if it returns nothing."
    ],
    "missing_return_compile_error": [
        "Ensure every possible if/else branch in a non-void function ends with a return statement."
    ],
    "pass_by_value_modification_bug": [
        "Pass the parameter by reference using & (for example, void swapValues(int &a, int &b)) so changes update the caller's variables."
    ],
    "duplicate_default_arguments": [
        "Keep the default value (e.g., int x = 10) only in the function prototype above main() and remove = 10 from the function definition."
    ],
    "function_argument_count_mismatch": [
        "Pass the exact number and types of arguments listed in the function's parameter declaration."
    ],
    "ambiguous_overloaded_call": [
        "Pass arguments whose types match one overloaded function exactly, or cast the argument such as print((double)5)."
    ],
    "infinite_recursion_crash": [
        "Add a clear base case at the start of the recursive function (such as if (n <= 1) return 1;) and make each recursive call smaller (n - 1)."
    ],
    "array_off_by_one_out_of_bounds": [
        "Change the loop condition from i <= size to i < size so indices stay within 0 to size - 1."
    ],
    "array_out_of_bounds_garbage": [
        "Keep all array indices strictly between 0 and size - 1."
    ],
    "negative_array_index_crash": [
        "Check that index variables (such as i - 1) never become negative before accessing arr[index]."
    ],
    "excess_array_initializers": [
        "Increase the array size inside [ ] to fit all values, or leave the brackets empty like int arr[] = {1, 2, 3, 4};."
    ],
    "array_parameter_sizeof_bug": [
        "Pass the array size as a second int parameter to the function: void printArray(int arr[], int size)."
    ],
    "direct_array_assignment_error": [
        "Use a for loop to copy elements individually (for (int i = 0; i < n; i++) arr1[i] = arr2[i];)."
    ],
    "comma_operator_in_2d_array": [
        "Access 2D array elements using two separate pairs of square brackets: matrix[row][col]."
    ],
    "cin_extraction_whitespace_stop": [
        "Use getline(cin, fullName); instead of cin >> fullName; when reading a string that may contain spaces."
    ],
    "getline_after_cin_newline_bug": [
        "Call cin.ignore(); right after cin >> var; before calling getline(cin, str); to clear the leftover newline."
    ],
    "reversed_stream_operator_arrows": [
        "Always use << with cout (cout << value;) and >> with cin (cin >> variable;)."
    ],
    "cin_fail_infinite_loop": [
        "When cin fails, call cin.clear(); and cin.ignore(1000, '\\n'); to reset the error flag and discard the invalid text."
    ],
    "missing_string_header_include": [
        "Add #include <string> at the top of your source file."
    ],
    "cstring_pointer_equality_bug": [
        "Use strcmp(str1, str2) == 0 from <cstring> to compare two char arrays, or use std::string which supports ==."
    ],
    "unterminated_char_array_print": [
        "Make the char array 1 element larger and include '\\0' at the end, or initialize it with a string literal like char word[] = \"Hello\";."
    ],
    "cstring_copy_buffer_overflow": [
        "Declare the destination char array large enough to hold all characters plus the closing '\\0', or use std::string."
    ],
    "unchecked_file_stream_open": [
        "Check if (!inFile.is_open()) right after opening a file and print an error message if the file could not be found."
    ],
    "file_eof_loop_duplicate_line": [
        "Put the read operation directly inside the while condition, such as while (getline(inFile, line)) or while (inFile >> value)."
    ],
    "wild_uninitialized_pointer_crash": [
        "Initialize every pointer before using it, either to nullptr or to a valid address (int* ptr = &x; or int* ptr = new int;)."
    ],
    "null_pointer_dereference_crash": [
        "Always check if (ptr != nullptr) before dereferencing *ptr or calling ptr->member."
    ],
    "missing_address_of_operator": [
        "Use the address-of operator & when pointing to a normal variable: int* ptr = &x;."
    ],
    "dangling_local_address_return": [
        "Return the variable normally by value (int instead of int*), or allocate dynamic memory if heap lifetime is required."
    ],
    "returned_local_pointer_garbage": [
        "Do not return a pointer or reference to a local variable declared inside a function; return by value instead."
    ],
    "use_after_delete_dereference": [
        "Set the pointer to nullptr immediately after deleting it (delete ptr; ptr = nullptr;) and do not use it afterward."
    ],
    "double_delete_memory_crash": [
        "Delete each dynamically allocated pointer only once and assign ptr = nullptr; right after delete ptr;."
    ],
    "mismatched_new_array_delete": [
        "Use delete[] ptr; (with square brackets) whenever freeing an array allocated with new Type[size]."
    ],
    "unfreed_dynamic_memory_leak": [
        "Free dynamically allocated memory with delete ptr; (or delete[] arr;) before the pointer goes out of scope or is reassigned."
    ],
    "uninitialized_pointer_garbage_read": [
        "Point the pointer to a valid initialized variable or allocate and initialize it with new int(0) before reading *ptr."
    ],
    "private_class_member_access": [
        "Add the public: access specifier above your class methods, or create public getter and setter functions to access private data."
    ],
    "default_private_inheritance_access": [
        "Write public in the inheritance header: class Derived : public Base."
    ],
    "constructor_with_return_type": [
        "Remove void or any other return type from the constructor declaration so it is simply ClassName(parameters)."
    ],
    "missing_default_constructor": [
        "Add a no-argument default constructor ClassName() { ... } to the class, or pass the required arguments when creating the object."
    ],
    "missing_base_default_constructor": [
        "Call the base class constructor in the derived constructor initializer list: Derived(int x) : Base(x) { }."
    ],
    "constructor_parameter_shadowing": [
        "Use this->x = x; inside the constructor, or give the constructor parameters distinct names like xVal."
    ],
    "uninitialized_class_member_math": [
        "Assign every class data member properly in the constructor using this->member = param; or a member initializer list."
    ],
    "modifying_member_in_const_method": [
        "Remove the const keyword from the member function if it is supposed to modify object data."
    ],
    "calling_nonconst_on_const_object": [
        "Mark read-only getter/display member functions as const (for example, void display() const)."
    ],
    "undefined_static_class_member": [
        "Define and initialize the static member outside the class in your .cpp file: int ClassName::count = 0;."
    ],
    "missing_class_method_definition": [
        "Provide the body for the declared member function using the scope resolution operator: void ClassName::funcName() { ... }."
    ],
    "shallow_copy_pointer_crash": [
        "Write a custom deep copy constructor that allocates its own new memory and copies the pointed-to values."
    ],
    "shallow_copy_dangling_member": [
        "Implement a deep copy constructor and overloaded assignment operator= whenever a class destructor deletes a pointer member."
    ],
    "abstract_class_instantiation_error": [
        "Create an object of a concrete derived subclass that implements the pure virtual function, and use a Base* pointer if needed."
    ],
    "derived_missing_pure_virtual": [
        "Implement every pure virtual function (= 0) from the base class in your derived class with the exact same function signature."
    ],
    "object_slicing_by_value": [
        "Change the function parameter to accept the base class by reference or pointer (Base& obj or Base* obj) instead of by value."
    ],
    "non_virtual_base_method_call": [
        "Add the virtual keyword to the function declaration in the base class (virtual void show()) so polymorphism works."
    ],
    "infinite_recursive_override_call": [
        "Prefix the base class method call with the base class name and scope resolution operator: Base::display();."
    ],
    "multiple_inheritance_ambiguity": [
        "Specify which base class method you want to call using ClassA::show() or use virtual inheritance for a shared base class."
    ],
    "overloaded_constructor_ambiguity": [
        "Remove the separate no-argument constructor if another constructor already provides default values for all parameters."
    ],
    "deleted_base_without_virtual_dtor": [
        "Make the base class destructor virtual (virtual ~Base() { }) whenever a class is used as a polymorphic base class."
    ],
    "uninitialized_class_attribute_print": [
        "Initialize all class member variables in the constructor before calling any display or print member function."
    ],
}

# -- 100 diagnostic rules (issue_id -> list of required observed symptoms) --
DIAGNOSTIC_RULES = {
    # 1. Basic Syntax & Preprocessor (14 rules)
    "missing_class_semicolon": ["compile_error", "error_after_class_or_struct"],
    "missing_statement_semicolon": ["compile_error", "expected_semicolon_msg"],
    "missing_iostream_header": ["undeclared_cout_or_cin", "missing_iostream_include"],
    "missing_std_qualification": ["undeclared_cout_or_cin", "missing_std_namespace"],
    "unclosed_curly_brace": ["unexpected_eof_msg", "missing_closing_brace"],
    "unclosed_multiline_comment": ["unexpected_eof_msg", "unclosed_block_comment"],
    "unterminated_string_literal": ["compile_error", "unclosed_string_quote"],
    "copied_smart_quotes_error": ["stray_character_msg", "smart_quote_copied"],
    "identifier_case_mismatch": ["undeclared_identifier_msg", "case_mismatch_identifier"],
    "reserved_keyword_identifier": ["compile_error", "keyword_used_as_name"],
    "invalid_digit_identifier": ["compile_error", "digit_starts_variable"],
    "duplicate_variable_declaration": ["redefinition_error_msg", "redeclared_in_same_scope"],
    "missing_header_include_guard": ["redefinition_error_msg", "header_included_twice"],
    "wrong_header_file_name": ["compile_error", "header_not_found_msg"],

    # 2. Variables, Data Types & Operators (14 rules)
    "uninitialized_variable_read": ["garbage_output", "uninitialized_local_var"],
    "integer_division_loss": ["decimal_part_lost", "both_operands_integers"],
    "implicit_float_to_int_truncation": ["decimal_part_lost", "float_assigned_to_int"],
    "invalid_float_modulo": ["invalid_operands_error", "modulo_on_float"],
    "division_by_zero_value_crash": ["crash_at_runtime", "divide_by_zero_value"],
    "const_variable_reassignment": ["read_only_assign_error", "const_var_modified"],
    "integer_arithmetic_overflow": ["wrong_calculation", "int_limit_exceeded"],
    "chained_relational_operator_bug": ["condition_always_true", "chained_comparison_used"],
    "char_assigned_string_literal": ["type_conversion_error", "char_in_double_quotes"],
    "multichar_single_quote_literal": ["garbage_output", "single_quote_multi_char"],
    "bitwise_operator_in_logic": ["wrong_calculation", "bitwise_in_condition"],
    "float_precision_comparison": ["builds_cleanly", "wrong_calculation"],
    "incompatible_type_assignment": ["compile_error", "type_conversion_error"],
    "uninitialized_variable_math": ["wrong_calculation", "uninitialized_local_var"],

    # 3. Control Flow: Conditionals & Loops (14 rules)
    "assignment_in_if_condition": ["condition_always_true", "single_equals_in_if"],
    "stray_semicolon_after_if": ["condition_always_true", "semicolon_after_if"],
    "else_without_matching_if": ["dangling_else_error", "semicolon_after_if"],
    "switch_case_fallthrough": ["next_case_also_runs", "missing_switch_break"],
    "switch_case_unbraced_variable": ["crosses_init_error", "var_in_case_no_braces"],
    "non_integer_switch_expression": ["switch_quantity_error", "float_in_switch"],
    "stray_semicolon_after_loop": ["infinite_loop_hang", "semicolon_after_loop"],
    "skipped_for_loop_body": ["loop_never_executes", "semicolon_after_loop"],
    "missing_while_loop_update": ["infinite_loop_hang", "loop_counter_not_updated"],
    "wrong_loop_step_direction": ["infinite_loop_hang", "wrong_loop_direction"],
    "wrong_loop_condition_bound": ["loop_never_executes", "wrong_loop_direction"],
    "misplaced_break_or_continue": ["compile_error", "break_outside_loop"],
    "uninitialized_loop_accumulator": ["garbage_output", "uninitialized_sum_var"],
    "uninitialized_product_accumulator": ["wrong_calculation", "uninitialized_sum_var"],

    # 4. Functions & Arrays (16 rules)
    "undeclared_function_below_main": ["undeclared_identifier_msg", "function_after_main"],
    "missing_function_body_link_error": ["linker_error", "function_after_main"],
    "missing_nonvoid_return": ["garbage_output", "missing_return_value"],
    "missing_return_compile_error": ["compile_error", "missing_return_value"],
    "pass_by_value_modification_bug": ["caller_var_unchanged", "pass_by_value_param"],
    "duplicate_default_arguments": ["redefinition_error_msg", "default_arg_redefined"],
    "function_argument_count_mismatch": ["compile_error", "arg_count_mismatch"],
    "ambiguous_overloaded_call": ["compile_error", "ambiguous_overload_msg"],
    "infinite_recursion_crash": ["crash_at_runtime", "missing_recursion_base"],
    "array_off_by_one_out_of_bounds": ["crash_at_runtime", "array_index_hit_size"],
    "array_out_of_bounds_garbage": ["garbage_output", "array_index_hit_size"],
    "negative_array_index_crash": ["crash_at_runtime", "negative_array_index"],
    "excess_array_initializers": ["compile_error", "array_init_too_many"],
    "array_parameter_sizeof_bug": ["wrong_calculation", "sizeof_array_param"],
    "direct_array_assignment_error": ["compile_error", "array_assigned_with_eq"],
    "comma_operator_in_2d_array": ["wrong_calculation", "comma_in_2d_index"],

    # 5. Strings, Console I/O & File I/O (10 rules)
    "cin_extraction_whitespace_stop": ["builds_cleanly", "cin_stops_at_space"],
    "getline_after_cin_newline_bug": ["builds_cleanly", "getline_skipped_input"],
    "reversed_stream_operator_arrows": ["invalid_operands_error", "wrong_stream_arrows"],
    "cin_fail_infinite_loop": ["infinite_loop_hang", "cin_letters_for_int"],
    "missing_string_header_include": ["compile_error", "missing_string_header"],
    "cstring_pointer_equality_bug": ["builds_cleanly", "cstrings_compared_eq"],
    "unterminated_char_array_print": ["garbage_output", "char_array_no_null"],
    "cstring_copy_buffer_overflow": ["crash_at_runtime", "strcpy_into_small_buf"],
    "unchecked_file_stream_open": ["garbage_output", "file_open_not_checked"],
    "file_eof_loop_duplicate_line": ["builds_cleanly", "eof_loop_extra_read"],

    # 6. Pointers & Dynamic Memory (10 rules)
    "wild_uninitialized_pointer_crash": ["crash_at_runtime", "uninitialized_ptr_used"],
    "null_pointer_dereference_crash": ["crash_at_runtime", "null_ptr_dereferenced"],
    "missing_address_of_operator": ["type_conversion_error", "ptr_assigned_int_val"],
    "dangling_local_address_return": ["crash_at_runtime", "return_local_var_addr"],
    "returned_local_pointer_garbage": ["garbage_output", "return_local_var_addr"],
    "use_after_delete_dereference": ["crash_at_runtime", "ptr_used_after_delete"],
    "double_delete_memory_crash": ["crash_at_runtime", "delete_called_twice"],
    "mismatched_new_array_delete": ["crash_at_runtime", "array_deleted_no_brackets"],
    "unfreed_dynamic_memory_leak": ["builds_cleanly", "new_without_delete"],
    "uninitialized_pointer_garbage_read": ["garbage_output", "uninitialized_ptr_used"],

    # 7. Classes & Object-Oriented Programming (22 rules)
    "private_class_member_access": ["private_access_error", "private_member_accessed"],
    "default_private_inheritance_access": ["private_access_error", "object_passed_by_val"],
    "constructor_with_return_type": ["compile_error", "ctor_has_return_type"],
    "missing_default_constructor": ["compile_error", "no_default_ctor_error"],
    "missing_base_default_constructor": ["no_default_ctor_error", "error_after_class_or_struct"],
    "constructor_parameter_shadowing": ["member_remains_garbage", "param_shadows_member"],
    "uninitialized_class_member_math": ["wrong_calculation", "member_remains_garbage"],
    "modifying_member_in_const_method": ["read_only_assign_error", "const_method_modifies"],
    "calling_nonconst_on_const_object": ["compile_error", "const_method_modifies"],
    "undefined_static_class_member": ["undefined_reference_msg", "static_member_no_def"],
    "missing_class_method_definition": ["linker_error", "undefined_reference_msg"],
    "shallow_copy_pointer_crash": ["delete_called_twice", "object_passed_by_val"],
    "shallow_copy_dangling_member": ["ptr_used_after_delete", "object_passed_by_val"],
    "abstract_class_instantiation_error": ["compile_error", "abstract_object_created"],
    "derived_missing_pure_virtual": ["no_default_ctor_error", "abstract_object_created"],
    "object_slicing_by_value": ["builds_cleanly", "object_passed_by_val"],
    "non_virtual_base_method_call": ["wrong_calculation", "object_passed_by_val"],
    "infinite_recursive_override_call": ["infinite_loop_hang", "missing_recursion_base"],
    "multiple_inheritance_ambiguity": ["ambiguous_overload_msg", "error_after_class_or_struct"],
    "overloaded_constructor_ambiguity": ["ambiguous_overload_msg", "no_default_ctor_error"],
    "deleted_base_without_virtual_dtor": ["new_without_delete", "ptr_used_after_delete"],
    "uninitialized_class_attribute_print": ["garbage_output", "member_remains_garbage"],
}

# -- opposite symptom pairs --
OPPOSITE_PAIRS = [
    ("compile_error", "builds_cleanly"),
    ("linker_error", "builds_cleanly"),
    ("compile_error", "linker_error"),
    ("infinite_loop_hang", "loop_never_executes"),
]


# -- Helpers for KB --
def opposite(symptom_a, symptom_b):
    """Return True if (symptom_a, symptom_b) is an opposite pair in exact KB order."""
    return (symptom_a, symptom_b) in OPPOSITE_PAIRS


def conflicting_observation(symptom, observed_symptoms):
    """Return True if an opposite symptom of `symptom` is already in `observed_symptoms`."""
    for a, b in OPPOSITE_PAIRS:
        if symptom == a and b in observed_symptoms:
            return True
        if symptom == b and a in observed_symptoms:
            return True
    return False


def possible_diagnosis(issue, observed_symptoms):
    """Return True if all required symptoms for `issue` are present in `observed_symptoms`."""
    required = DIAGNOSTIC_RULES.get(issue)
    if not required:
        return False
    return all(symptom in observed_symptoms for symptom in required)


def diagnosis(issue, observed_symptoms):
    """Return True if `issue` satisfies all required symptoms in `observed_symptoms`."""
    return possible_diagnosis(issue, observed_symptoms)


def diagnosis_explanation(issue):
    """Return (category, description) for `issue`, or None if unknown."""
    return ISSUE_DESCRIPTIONS.get(issue)


def diagnosis_action(issue):
    """Return list of recommended actions for `issue`."""
    return list(RECOMMENDED_ACTIONS.get(issue, []))
