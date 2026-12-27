#include <stdio.h>
#include <string.h>
struct S { char name[10]; int age; float salary; };
union  U { char name[10]; int age; float salary; };
int main(void)
{
    struct S s;
    union U u;
    printf("struct: %d bytes, union: %d bytes\n",
           (int)sizeof(s), (int)sizeof(u));
    strcpy(s.name, "Asha"); s.age = 30; s.salary = 500;
    printf("struct: %s %d %.0f\n", s.name, s.age, s.salary);
    strcpy(u.name, "Asha");
    u.age = 30;                     /* writes over the name */
    printf("union: age = %d, name is \"%s\"? %s\n", u.age, "Asha",
           strcmp(u.name, "Asha") == 0 ? "yes" : "no, it is lost");
    return 0;
}
