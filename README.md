# Python and backend exception handling

100 standalone practice programs in two sets of 50.

| Section | Start here | What to practise |
| --- | --- | --- |
| Python | [Age conversion](01_integer_value_error.py) | Values, collections, functions, files and parsing |
| Backend | [Customer lookup](backend/01_customer_not_found_404.py) | HTTP responses, authentication, external services and database errors |

Each example starts with the input. Follow the risky operation in `try`, the matching error in `except`, the successful result in `else` and the final step in `finally`.

Try [division](03_zero_division_error.py) with `item_count = 0`, then change it to `3`. The second run should print `40.0`. Watch which lines run both times.

The first 50 use the Python standard library. The [backend setup guide](backend/README.md) explains how to install Requests and SQLAlchemy for the second set. These scripts simulate backend scenarios and print HTTP status codes. They run without a web server.

## Run one example

Open this folder in VS Code. In PowerShell, run one file at a time:

```powershell
python .\01_integer_value_error.py
```

If your Windows installation uses the Python launcher, use:

```powershell
py .\01_integer_value_error.py
```

The examples use Python's standard library. No extra packages are required.

## Files

- `01_integer_value_error.py`
- `02_float_value_error.py`
- `03_zero_division_error.py`
- `04_add_string_integer_type_error.py`
- `05_subtract_string_type_error.py`
- `06_invalid_binary_value_error.py`
- `07_int_from_list_type_error.py`
- `08_exponential_overflow_error.py`
- `09_complex_order_type_error.py`
- `10_blank_input_value_error.py`
- `11_list_index_error.py`
- `12_float_list_index_type_error.py`
- `13_list_remove_value_error.py`
- `14_tuple_append_attribute_error.py`
- `15_tuple_unpack_value_error.py`
- `16_string_assignment_type_error.py`
- `17_dictionary_key_error.py`
- `18_unhashable_dictionary_key.py`
- `19_unhashable_set_item.py`
- `20_set_index_type_error.py`
- `21_range_index_error.py`
- `22_bytes_index_error.py`
- `23_byte_range_value_error.py`
- `24_memoryview_type_error.py`
- `25_none_not_iterable_type_error.py`
- `26_boolean_not_iterable_type_error.py`
- `27_membership_type_error.py`
- `28_len_integer_type_error.py`
- `29_empty_iterator_stop_iteration.py`
- `30_attribute_typo_error.py`
- `31_name_typo_error.py`
- `32_unbound_local_error.py`
- `33_missing_function_argument_type_error.py`
- `34_extra_function_argument_type_error.py`
- `35_keyword_argument_type_error.py`
- `36_assertion_error_marks.py`
- `37_recursion_error_base_case.py`
- `38_syntax_error_compile.py`
- `39_indentation_error_compile.py`
- `40_module_not_found_error.py`
- `41_file_not_found_error.py`
- `42_file_exists_error.py`
- `43_permission_error.py`
- `44_unicode_decode_error.py`
- `45_unicode_encode_error.py`
- `46_json_decode_error.py`
- `47_invalid_regex_error.py`
- `48_invalid_date_value_error.py`
- `49_decimal_invalid_operation.py`
- `50_exception_chaining_finally.py`
## Study steps

1. Read the title and learning objective.
2. Predict the error before running the program.
3. Run the file and notice the exception type and message.
4. Read the correction and compare the output.
5. Explain in your own words why the correction works.

Some error-message wording varies by Python version. Focus on the exception type and the cause.
