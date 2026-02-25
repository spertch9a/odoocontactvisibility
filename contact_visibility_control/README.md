# Contact Visibility Control Module

[![Odoo Version](https://img.shields.io/badge/Odoo-16%20%7C%2017%20%7C%2018-blue.svg)](https://www.odoo.com)
[![License](https://img.shields.io/badge/License-OPL--1-red.svg)](https://www.odoo.com/documentation/16.0/legal/licenses.html)

## Overview
This Odoo module controls the visibility of contacts based on user roles, ensuring that users only see relevant contacts for their job function.

**Compatible with Odoo 16, 17, and 18.**

## Features

### Contact Visibility Rules

1. **Sales Users** - Can only see customers
   - Contacts with `customer_rank > 0`
   - Read, Write, Create permissions (no Delete)

2. **Purchase Users** - Can only see vendors
   - Contacts with `supplier_rank > 0`
   - Read, Write, Create permissions (no Delete)

3. **Employees** - Can only see colleagues
   - Contacts linked to employees (`employee_ids != False`)
   - Read, Write, Create permissions (no Delete)

4. **Project Managers** - Can only see project clients
   - Contacts linked to projects (`project_ids != False`)
   - Read, Write, Create permissions (no Delete)

5. **Administrators** - Full access to all contacts
   - No restrictions
   - Full CRUD permissions

## Installation

1. Copy the `contact_visibility_control` folder to your Odoo addons directory
2. Update the apps list in Odoo
3. Install the module from Apps menu

## Configuration

### Assigning User Groups

After installation, assign users to the appropriate visibility groups:

1. Go to **Settings → Users & Companies → Users**
2. Select a user
3. In the **Contact Visibility** section, assign the appropriate group:
   - Sales Contact Visibility
   - Purchase Contact Visibility
   - Employee Contact Visibility
   - Project Manager Contact Visibility
   - Full Contact Access (for administrators)

### Important Notes

- Users can only be assigned to ONE visibility group at a time
- Administrators should be assigned to "Full Contact Access" group
- The module works in conjunction with existing Odoo security groups
- Record rules are applied automatically based on group membership

## Technical Details

### Dependencies
- `base`
- `contacts`
- `sale`
- `purchase`
- `hr`
- `project`

### Security Implementation

The module uses Odoo's record rules (`ir.rule`) to filter contacts based on:
- Customer rank for sales users
- Supplier rank for purchase users
- Employee relationship for employees
- Project relationship for project managers

### File Structure
```
contact_visibility_control/
├── __init__.py
├── __manifest__.py
├── README.md
└── security/
    ├── contact_security_groups.xml
    ├── contact_security_rules.xml
    └── ir.model.access.csv
```

## Usage Examples

### Sales Person
- Can view and edit customer contacts
- Cannot see vendor-only contacts
- Cannot see employee contacts without customer status

### Purchase Manager
- Can view and edit vendor contacts
- Cannot see customer-only contacts
- Can create new vendor contacts

### Regular Employee
- Can view colleague information
- Cannot see external contacts (customers/vendors)
- Useful for internal directory access

### Project Manager
- Can view contacts associated with projects
- Useful for project-specific client management
- Cannot see unrelated contacts

## Troubleshooting

### User cannot see expected contacts
1. Verify the user is assigned to the correct visibility group
2. Check that contacts have the appropriate flags set:
   - Customers: `customer_rank > 0`
   - Vendors: `supplier_rank > 0`
   - Employees: Linked to employee record
   - Project clients: Linked to project

### User sees too many contacts
1. Check if user has multiple visibility groups assigned
2. Verify user is not in "Full Contact Access" group
3. Check for conflicting record rules from other modules

## Support

For issues or questions, contact ARTIFICIUM support at support@artificium.dz

## License
OPL-1 (Odoo Proprietary License)

## Version
1.0.0 (Compatible with Odoo 16, 17, 18)
