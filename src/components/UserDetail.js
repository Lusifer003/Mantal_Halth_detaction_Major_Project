import React, { Component } from "react";
import { TextField, Button } from "@mui/material";
import Radio from "@mui/material/Radio";
import RadioGroup from "@mui/material/RadioGroup";
import FormControlLabel from "@mui/material/FormControlLabel";
import FormControl from "@mui/material/FormControl";
import FormLabel from "@mui/material/FormLabel";
import "./home.css";

export default class UserDetail extends Component {
    check = (e) => {
        e.preventDefault();
        const { values, nextSection, givenName_Modification } = this.props;
        if (!values.givenName || /^\s*$/.test(values.givenName)) {
            alert("Please Enter Name.");
        } else if (!/^[A-Za-z\s]+$/.test(values.givenName)) {
            alert("Given Name should only contain alphabetic characters.");
        } else if (!values.age) {
            alert("Please Enter Age.");
        } else if (!(values.age >= 1 && values.age <= 120)) {
            alert("Please Enter a Valid Age Range Between 1 and 120.");
        } else if (!values.gender) {
            alert("Please Select Gender.");
        } else if (!values.family_history) {
            alert("All The Fields are Mandatory.");
        } else {
            givenName_Modification("givenName")(values.givenName);
            nextSection();
        }
    };
    

    render() {
        const { values, handleChange } = this.props;
        return (
            <div className="stylings">
                <form className="userdetail">
                    <div style={{ width: "100%", color: "#054f99", padding: "1%", fontWeight: "bold" }}>
                        <h3 align="left">1/5</h3>
                    </div>
                    <TextField
                        required
                        id="outlined-required"
                        label="Given Name"
                        variant="filled"
                        onChange={handleChange("givenName")}
                        value={values.givenName}
                        fullWidth
                    />
                    <br />
                    <TextField
                        required
                        type="number"
                        id="outlined-required"
                        label="Age"
                        variant="filled"
                        onChange={handleChange("age")}
                        value={values.age || ""}
                    />
                    <br />
                    <FormControl required>
                        <FormLabel id="demo-row-radio-buttons-group-label" align="left">
                            Gender
                        </FormLabel>
                        <RadioGroup
                            row
                            aria-labelledby="demo-row-radio-buttons-group-label"
                            name="row-radio-buttons-group"
                            value={values.gender}
                            onChange={handleChange("gender")}
                        >
                            <FormControlLabel value={0} control={<Radio />} label="Female" />
                            <FormControlLabel value={1} control={<Radio />} label="Male" />
                            <FormControlLabel value={2} control={<Radio />} label="Other" />
                        </RadioGroup>
                    </FormControl>
                    <br />
                    <FormControl required>
							<FormLabel id="demo-row-radio-buttons-group-label">
								Do you have a family history of mental illness ?
							</FormLabel>
							<RadioGroup
								row
								aria-labelledby="demo-row-radio-buttons-group-label"
								name="row-radio-buttons-group"
								value={values.family_history}
								onChange={handleChange("family_history")}
							>
								<FormControlLabel value={1} control={<Radio />} label="Yes" />
								<FormControlLabel value={0} control={<Radio />} label="No" />
							</RadioGroup>
						</FormControl>
                    <br />
                    <div style={{ width: "100%" }}>
                        <Button className="rightBtn" onClick={this.check}>Continue</Button>
                    </div>
                </form>
            </div>
        );
    }
}
