import React, { Component } from 'react';
import { List, ListItem, ListItemText, Button } from '@mui/material';
import { Navigate } from 'react-router-dom';
import "./home.css";

export default class Confirm extends Component {
  back = (e) => {
    e.preventDefault();
    this.props.prevSection();
  };

  continue = (e) => {
    e.preventDefault();
    this.props.nextSection();
  };

  revert = (e) => {
    e.preventDefault();
    this.props.revert();
  };

  state = {
    result: false,
    redirectss: false,
  };

  redirect = (e) => {
    e.preventDefault();
    this.setState({ redirectss: true });
  };

  submit = async (e) => {
    e.preventDefault();
    const { values } = this.props;
    console.log(values.givenName)

    try {
      const response = await fetch('/postSurveyData', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          name: values.givenName,
          age: parseInt(values.age),
          gender: parseInt(values.gender),
          family_history: parseInt(values.family_history),
          work_interfere: parseInt(values.work_interfere),
          no_employees: parseInt(values.no_employees),
          remote_work: parseInt(values.remote_work),
          tech_company: parseInt(values.tech_company),
          benefits: parseInt(values.benefits),
          care_options: parseInt(values.care_options),
          wellness_program: parseInt(values.wellness_program),
          seek_help: parseInt(values.seek_help),
          anonymity: parseInt(values.anonymity),
          leave: parseInt(values.leave),
          mental_health_consequence: parseInt(values.mental_health_consequence),
          phys_health_consequence: parseInt(values.phys_health_consequence),
          coworkers: parseInt(values.coworkers),
          supervisor: parseInt(values.supervisor),
          mental_health_interview: parseInt(values.mental_health_interview),
          phys_health_interview: parseInt(values.phys_health_interview),
          mental_vs_physical: parseInt(values.mental_vs_physical),
          obs_consequence: parseInt(values.obs_consequence),
        }),
      });

      if (!response.ok) {
        throw new Error('Failed to submit survey data');
      }

      const json = await response.json();
      const treat = json.msg.toString();

      values.treatment = treat;

      this.setState({
        result: true,
      });
    } catch (error) {
      console.error(error);
    }
  };

  render() {
    const { values } = this.props;
    const { result, redirectss } = this.state;

    if (redirectss) {
      return <Navigate to='/help/' replace={true} />;
    } else {
      return (
        <>
          {!result ? (
            <div className='userdetails'>
              <List>
                <ListItem>
                  <ListItemText primary="Given Name" secondary={values.givenName} />
                </ListItem>
                <ListItem>
                  <ListItemText primary="Age" secondary={values.age} />
                </ListItem>
                <ListItem>
                  <ListItemText primary="Gender" secondary={values.gender === '0' ? ("Female") : values.gender === '1' ? ("Male") : values.gender === '2' ? ("Other") : ("")} />
                </ListItem>
                <ListItem>
                  <ListItemText primary="Do you have a family history of mental illness ?" secondary={values.family_history === '0' ? ("No") : values.family_history === '1' ? ("Yes") : ("")} />
                </ListItem>
                <ListItem>
                  <ListItemText primary="If you have a mental health condition, do you feel that it interferes with your work ?" secondary={values.work_interfere === '0' ? ("Never") : values.work_interfere === '1' ? ("Rarely") : values.work_interfere === '2' ? ("Sometimes") : values.work_interfere === '3' ? ("Often") : ("")} />
                </ListItem>
                <ListItem>
                  <ListItemText primary="How many employees does your's company or organization have ?" secondary={values.no_employees === '0' ? ("N/A") : values.no_employees === '1' ? ("0 - 50") : values.no_employees === '2' ? ("51 - 200") : values.no_employees === '3' ? ("201 - 1000") : values.no_employees === '4' ? ("More than 1000") : ("")} />
                </ListItem>
                <ListItem>
                  <ListItemText primary="Do you work remotely (outside of an office) at least 50% of the time?" secondary={values.remote_work === '0' ? ("No") : values.remote_work === '1' ? ("Yes") : ("")} />
                </ListItem>
                <ListItem>
                  <ListItemText primary="Is your employer primarily a tech company or organization ?" secondary={values.tech_company === '0' ? ("No") : values.tech_company === '1' ? ("Yes") : ("")} />
                </ListItem>
                <ListItem>
                  <ListItemText primary="Does your employer provide mental health benefits?" secondary={values.benefits === '0' ? ("No") : values.benefits === '1' ? ("Yes") : values.benefits === '2' ? "Don't Know" : ("")} />
                </ListItem>
                <ListItem>
                  <ListItemText primary="Do you know the options for mental health care your employer provides?" secondary={values.care_options === '0' ? ("No") : values.care_options === '1' ? ("Yes") : values.care_options === '2' ? ("Not Sure") : ("")} />
                </ListItem>
                <ListItem>
                  <ListItemText primary="Has your employer ever discussed mental health as part of an employee wellness program?" secondary={values.wellness_program === '0' ? ("No") : values.wellness_program === '1' ? ("Yes") : values.wellness_program === '2' ? ("Don't Know") : ("")} />
                </ListItem>
                <ListItem>
                  <ListItemText primary="Does your employer provide resources to learn more about mental health issues and how to seek help?" secondary={values.seek_help === '0' ? ("No") : values.seek_help === '1' ? ("Yes") : values.seek_help === '2' ? ("Don't Know") : ("")} />
                </ListItem>
                <ListItem>
                  <ListItemText primary="Is your anonymity protected if you choose to take advantage of mental health or substance abuse treatment" secondary={values.anonymity === '0' ? ("No") : values.anonymity === '1' ? ("Yes") : values.anonymity === '2' ? ("Don't Know") : ("")} />
                </ListItem>
                <ListItem>
                  <ListItemText primary="How easy is it for you to take medical leave for a mental health condition?" secondary={values.leave === '0' ? ("SomeWhat Dificult") : values.leave === '1' ? ("SomeWhat Easy") : values.leave === '2' ? ("Don't Know") : ("")} />
                </ListItem>
                <ListItem>
                  <ListItemText primary="Do you think that discussing a mental health issue with your employer would have negative consequences?" secondary={values.mental_health_consequence === '0' ? ("No") : values.mental_health_consequence === '1' ? ("Yes") : values.mental_health_consequence === '2' ? ("Maybe") : ("")} />
                </ListItem>
                <ListItem>
                  <ListItemText primary="Do you think that discussing a physical health issue with your employer would have negative consequences?" secondary={values.phys_health_consequence === '0' ? ("No") : values.phys_health_consequence === '1' ? ("Yes") : values.phys_health_consequence === '2' ? ("Maybe") : ("")} />
                </ListItem>
                <ListItem>
                  <ListItemText primary="Would you be willing to discuss a mental health issue with your coworkers?" secondary={values.coworkers === '0' ? ("No") : values.coworkers === '1' ? ("Yes") : values.coworkers === '2' ? ("Some Of Them") : ("")} />
                </ListItem>
                <ListItem>
                  <ListItemText primary="Would you be willing to discuss a mental health issue with your direct supervisor(s)?" secondary={values.supervisor === '0' ? ("No") : values.supervisor === '1' ? ("Yes") : values.supervisor === '2' ? ("Some Of Them") : ("")} />
                </ListItem>
                <ListItem>
                  <ListItemText primary="Would you bring up a mental health issue with a potential employer in an interview?" secondary={values.mental_health_interview === '0' ? ("No") : values.mental_health_interview === '1' ? ("Yes") : values.mental_health_interview === '2' ? ("Maybe") : ("")} />
                </ListItem>
                <ListItem>
                  <ListItemText primary="Would you bring up a physical health issue with a potential employer in an interview?" secondary={values.phys_health_interview === '0' ? ("No") : values.phys_health_interview === '1' ? ("Yes") : values.phys_health_interview === '2' ? ("Maybe") : ("")} />
                </ListItem>
                <ListItem>
                  <ListItemText primary="Do you feel that your employer takes mental health as seriously as physical health?" secondary={values.mental_vs_physical === '0' ? ("No") : values.mental_vs_physical === '1' ? ("Yes") : values.mental_vs_physical === '2' ? ("Don't Know") : ("")} />
                </ListItem>
                <ListItem>
                  <ListItemText primary="Have you heard of or observed negative consequences for coworkers with mental health conditions in your" secondary={values.obs_consequence === '0' ? ("No") : values.obs_consequence === '1' ? ("Yes") : ("")} />
                </ListItem>
              </List>
              <br />
              <div style={{ width: '100%' }}>
                <Button className='leftBtn' onClick={this.back}>
                  Back
                </Button>
                <Button className='submitBtn' onClick={this.submit}>
                  Submit
                </Button>
              </div>
            </div>
          ) : (
            <>
              {values.treatment === '0' ? (
                <div className='stylings'>
                  <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1440 320">
                    <path fill="#05386b" fillOpacity="1" d="M0,32L48,48C96,64,192,96,288,96C384,96,480,64,576,64C672,64,768,96,864,101.3C960,107,1056,85,1152,101.3C1248,117,1344,171,1392,197.3L1440,224L1440,0L1392,0C1344,0,1248,0,1152,0C1056,0,960,0,864,0C768,0,672,0,576,0C480,0,384,0,288,0C192,0,96,0,48,0L0,0Z"></path>
                  </svg>
                  <div className='resultdetail'>
                    <h1 align="center">Hi {values.givenName},</h1>
                    <h2 align="center">Our Test Analysis Says That You may not encounter depression considering the factors.</h2>
                    <Button className='redoBtn' onClick={this.revert}>
                      Redo Survey
                    </Button>
                  </div>
                </div>
              ) : values.treatment === '1' ? (
                <div className='stylings'>
                  <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1440 320">
                    <path fill="#05386b" fillOpacity="1" d="M0,32L48,48C96,64,192,96,288,96C384,96,480,64,576,64C672,64,768,96,864,101.3C960,107,1056,85,1152,101.3C1248,117,1344,171,1392,197.3L1440,224L1440,0L1392,0C1344,0,1248,0,1152,0C1056,0,960,0,864,0C768,0,672,0,576,0C480,0,384,0,288,0C192,0,96,0,48,0L0,0Z"></path>
                  </svg>
                  <div className='resultdetail'>
                    <h1 align="center">Hi {values.givenName},</h1>
                    <h2 align="center">Our Test Analysis Says That You may encounter depression considering the factors.</h2>
                    <div style={{ width: "100%", display: "flex", justifyContent: "space-evenly" }}>
                      <Button className='redoBtn' onClick={this.revert}>
                        Redo Survey
                      </Button>
                      &nbsp;&nbsp;
                      <Button className='helpBtn' onClick={this.redirect}>
                        Take SELF-HELP
                      </Button>
                    </div>
                  </div>
                </div>
              ) : null}
            </>
          )}
        </>
      );
    }
  }
}
